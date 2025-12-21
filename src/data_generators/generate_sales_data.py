"""
Sales Data Generator
Generates realistic sales transaction data
"""

import random
from datetime import datetime, timedelta
from typing import List, Dict
import pandas as pd
import numpy as np


class SalesDataGenerator:
    """Generate realistic sales transaction data"""
    
    def __init__(self, seed: int = 42):
        """Initialize the generator with a random seed"""
        random.seed(seed)
        np.random.seed(seed)
        
    def generate_transactions(
        self,
        num_records: int,
        start_date: str = "2020-01-01",
        end_date: str = "2023-12-31",
        customer_ids: List[int] = None,
        product_ids: List[int] = None
    ) -> pd.DataFrame:
        """
        Generate sales transaction data
        
        Args:
            num_records: Number of transactions to generate
            start_date: Start date for transactions
            end_date: End date for transactions
            customer_ids: List of valid customer IDs
            product_ids: List of valid product IDs
            
        Returns:
            DataFrame with sales transactions
        """
        if customer_ids is None:
            customer_ids = list(range(1, 10001))
        if product_ids is None:
            product_ids = list(range(1, 1001))
            
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        date_range = (end - start).days
        
        transactions = []
        for i in range(num_records):
            transaction_date = start + timedelta(days=random.randint(0, date_range))
            transaction = {
                'transaction_id': i + 1,
                'customer_id': random.choice(customer_ids),
                'product_id': random.choice(product_ids),
                'quantity': random.randint(1, 10),
                'unit_price': round(random.uniform(10.0, 1000.0), 2),
                'transaction_date': transaction_date.strftime("%Y-%m-%d"),
                'transaction_time': f"{random.randint(0, 23):02d}:{random.randint(0, 59):02d}:{random.randint(0, 59):02d}",
                'channel': random.choice(['online', 'retail', 'mobile', 'partner']),
                'payment_method': random.choice(['credit_card', 'debit_card', 'paypal', 'cash'])
            }
            transaction['amount'] = round(transaction['quantity'] * transaction['unit_price'], 2)
            transactions.append(transaction)
            
        df = pd.DataFrame(transactions)
        return df
    
    def save_to_csv(self, df: pd.DataFrame, filepath: str):
        """Save DataFrame to CSV file"""
        df.to_csv(filepath, index=False)
        print(f"Saved {len(df)} records to {filepath}")
        
    def save_to_parquet(self, df: pd.DataFrame, filepath: str):
        """Save DataFrame to Parquet file"""
        df.to_parquet(filepath, index=False, compression='snappy')
        print(f"Saved {len(df)} records to {filepath}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate sales data')
    parser.add_argument('--records', type=int, default=10000, help='Number of records to generate')
    parser.add_argument('--format', choices=['csv', 'parquet'], default='csv', help='Output format')
    parser.add_argument('--output', default='data/sales', help='Output file path (without extension)')
    
    args = parser.parse_args()
    
    generator = SalesDataGenerator()
    df = generator.generate_transactions(args.records)
    
    if args.format == 'csv':
        generator.save_to_csv(df, f"{args.output}.csv")
    else:
        generator.save_to_parquet(df, f"{args.output}.parquet")
