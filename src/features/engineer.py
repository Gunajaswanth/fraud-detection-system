import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class FeatureEngineer:
    """
    Transforms raw transaction data into features for fraud detection model.
    Supports both batch (training) and online (inference) modes.
    """
    
    def __init__(self):
        self.customer_stats = {}
        self.merchant_stats = {}
        
    def fit(self, df: pd.DataFrame):
        """
        Compute historical statistics for normalization and aggregation limits.
        For a production system, these would be loaded from a Feature Store.
        """
        print("⚙️ Fitting feature engineer on historical data...")
        
        # Calculate customer average amounts for normalization
        self.customer_stats = df.groupby('user_id')['amount'].agg(['mean', 'std']).to_dict('index')
        
        # Calculate merchant risk profiles
        merchant_fraud = df[df['is_fraud'] == 1].groupby('merchant_id').size()
        merchant_total = df.groupby('merchant_id').size()
        self.merchant_stats = (merchant_fraud / merchant_total).fillna(0).to_dict()
        
        print(f"✅ Fitted stats for {len(self.customer_stats)} users and {len(self.merchant_stats)} merchants")
        return self

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Generate all features for a batch of transactions.
        """
        df = df.copy()
        print(f"🔄 Transforming {len(df)} transactions...")
        
        # 1. Time-based Features
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['hour_of_day'] = df['timestamp'].dt.hour
        df['day_of_week'] = df['timestamp'].dt.dayofweek
        df['is_night'] = df['hour_of_day'].apply(lambda x: 1 if x < 6 or x > 22 else 0)
        df['is_weekend'] = df['day_of_week'].apply(lambda x: 1 if x >= 5 else 0)
        
        # 2. Amount Features
        # Normalized amount relative to user's history (Z-score)
        def get_user_zscore(row):
            stats = self.customer_stats.get(row['user_id'], {'mean': 50, 'std': 20})
            if stats.get('std', 0) == 0: 
                return 0
            return (row['amount'] - stats.get('mean', 50)) / stats.get('std', 20)

        df['amount_zscore'] = df.apply(get_user_zscore, axis=1)
        df['log_amount'] = np.log1p(df['amount'])
        
        # 3. Velocity Features - Simpler approach using time-based grouping
        df = df.sort_values(['user_id', 'timestamp']).reset_index(drop=True)
        
        # For each user, calculate transaction counts in different time windows
        def calc_velocity_features(group):
            group = group.sort_values('timestamp').reset_index(drop=True)
            
            # Initialize arrays for velocity features
            user_tx_count_1h = []
            user_tx_count_24h = []
            user_tx_amount_1h = []
            user_tx_amount_24h = []
            
            for i, row in group.iterrows():
                current_time = row['timestamp']
                
                # Look back 1 hour (excluding current transaction)
                one_hour_ago = current_time - timedelta(hours=1)
                past_1h = group[(group['timestamp'] > one_hour_ago) & (group['timestamp'] < current_time)]
                
                # Look back 24 hours
                day_ago = current_time - timedelta(hours=24)
                past_24h = group[(group['timestamp'] > day_ago) & (group['timestamp'] < current_time)]
                
                user_tx_count_1h.append(len(past_1h))
                user_tx_count_24h.append(len(past_24h))
                user_tx_amount_1h.append(past_1h['amount'].sum())
                user_tx_amount_24h.append(past_24h['amount'].sum())
            
            group['user_tx_count_1h'] = user_tx_count_1h
            group['user_tx_count_24h'] = user_tx_count_24h
            group['user_tx_amount_1h'] = user_tx_amount_1h
            group['user_tx_amount_24h'] = user_tx_amount_24h
            
            return group
        
        df = df.groupby('user_id', group_keys=False).apply(calc_velocity_features)
        
        # 4. Merchant Features
        df['merchant_risk_score'] = df['merchant_id'].map(self.merchant_stats).fillna(0)
        
        # 5. Interaction Features
        # Ratio of current amount to historical average (avoid division by zero)
        df['amt_vs_user_avg'] = df.apply(
            lambda row: row['amount'] / self.customer_stats.get(row['user_id'], {'mean': 50})['mean'] 
            if self.customer_stats.get(row['user_id'], {'mean': 50})['mean'] > 0 else 1,
            axis=1
        )
        
        # Ratio vs 24h average
        df['amt_vs_24h_avg'] = df.apply(
            lambda row: row['amount'] / (row['user_tx_amount_24h'] / max(row['user_tx_count_24h'], 1)) 
            if row['user_tx_amount_24h'] > 0 else 1,
            axis=1
        )
        
        # Distance variance (location entropy) - simpler calculation
        location_std = df.groupby('user_id')[['location_lat', 'location_lon']].transform('std').fillna(0)
        df['location_entropy'] = np.sqrt(location_std['location_lat']**2 + location_std['location_lon']**2)
        
        # Feature list for model
        feature_cols = [
            'amount', 'log_amount', 'hour_of_day', 'day_of_week', 'is_night', 'is_weekend',
            'amount_zscore', 'user_tx_count_1h', 'user_tx_count_24h',
            'user_tx_amount_1h', 'user_tx_amount_24h', 
            'merchant_risk_score', 'amt_vs_user_avg', 'amt_vs_24h_avg',
            'location_lat', 'location_lon', 'location_entropy'
        ]
        
        # Keep is_fraud if it exists (for training)
        if 'is_fraud' in df.columns:
            return df[feature_cols + ['is_fraud']]
        
        return df[feature_cols]

if __name__ == "__main__":
    # Quick test
    print("🧪 Testing Feature Engineer...\n")
    
    # Load sample data
    try:
        df = pd.read_csv("data/raw/transactions.csv")
        print(f"📊 Loaded {len(df)} transactions from data/raw/transactions.csv")
        
        # Initialize and run
        engineer = FeatureEngineer()
        engineer.fit(df)
        
        features_df = engineer.transform(df)
        
        print("\n✅ Feature Generation Successful!")
        print(f"Input shape: {df.shape}")
        print(f"Output shape: {features_df.shape}")
        print(f"Total features created: {len([c for c in features_df.columns if c != 'is_fraud'])}")
        
        print("\n📋 Feature List:")
        for i, col in enumerate(features_df.columns, 1):
            if col != 'is_fraud':
                print(f"  {i:2d}. {col}")
        
        print("\n🎯 Sample Features (first 5 rows):")
        print(features_df.head().to_string())
        
        print("\n📊 Feature Statistics:")
        print(features_df.describe().to_string())
        
        # Save processed data
        features_df.to_csv("data/processed/features.csv", index=False)
        print("\n💾 Saved features to data/processed/features.csv")
        print(f"📈 Features shape: {features_df.shape}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        print("\nMake sure you run 'python src/data/generate_synthetic_data.py' first!")
