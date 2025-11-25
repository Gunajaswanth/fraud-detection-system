import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_transactions(n_transactions=10000, fraud_rate=0.05):
    """
    Generate synthetic transaction data for training
    
    Args:
        n_transactions: Number of transactions to generate
        fraud_rate: Percentage of fraudulent transactions (default 5%)
    
    Returns:
        DataFrame with transaction data
    """
    
    np.random.seed(42)
    
    # Generate base transactions
    data = {
        'transaction_id': [f'txn_{i:06d}' for i in range(n_transactions)],
        'user_id': [f'user_{np.random.randint(1, 5000):05d}' for _ in range(n_transactions)],
        'merchant_id': [f'merchant_{np.random.randint(1, 1000):04d}' for _ in range(n_transactions)],
        'amount': np.random.exponential(scale=50, size=n_transactions),
        'timestamp': [datetime.now() - timedelta(hours=np.random.randint(0, 24*30)) for _ in range(n_transactions)],
        'device_type': np.random.choice(['mobile', 'web', 'atm'], size=n_transactions),
        'location_lat': np.random.uniform(25, 50, size=n_transactions),
        'location_lon': np.random.uniform(-125, -65, size=n_transactions),
    }
    
    df = pd.DataFrame(data)
    
    # Add fraud labels
    fraud_count = int(n_transactions * fraud_rate)
    fraud_indices = np.random.choice(n_transactions, size=fraud_count, replace=False)
    df['is_fraud'] = 0
    df.loc[fraud_indices, 'is_fraud'] = 1
    
    # Make fraudulent transactions more suspicious
    df.loc[fraud_indices, 'amount'] = df.loc[fraud_indices, 'amount'] * 3
    
    return df

if __name__ == '__main__':
    print("🚀 Generating synthetic transaction data...")
    
    # Generate data
    df = generate_synthetic_transactions(n_transactions=10000)
    
    # Save to CSV
    df.to_csv('data/raw/transactions.csv', index=False)
    print(f"✅ Saved {len(df)} transactions to data/raw/transactions.csv")
    
    # Print statistics
    print(f"\n📊 Transaction Statistics:")
    print(f"  Total transactions: {len(df)}")
    print(f"  Fraudulent: {df['is_fraud'].sum()} ({df['is_fraud'].mean()*100:.2f}%)")
    print(f"  Legitimate: {(1-df['is_fraud']).sum()}")
    print(f"\n💰 Amount Statistics:")
    print(f"  Mean: ${df['amount'].mean():.2f}")
    print(f"  Median: ${df['amount'].median():.2f}")
    print(f"  Max: ${df['amount'].max():.2f}")
    
    print(f"\n🎯 Sample Transactions:")
    print(df.head(10))
