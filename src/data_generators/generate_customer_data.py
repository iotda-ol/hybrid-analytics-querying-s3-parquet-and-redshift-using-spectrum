"""
Customer Data Generator
Generates realistic customer dimension data
"""

import random
from datetime import datetime, timedelta
from typing import List
import pandas as pd
from faker import Faker


class CustomerDataGenerator:
    """Generate realistic customer dimension data"""
    
    def __init__(self, seed: int = 42, locale: str = 'en_US'):
        """Initialize the generator"""
        self.fake = Faker(locale)
        Faker.seed(seed)
        random.seed(seed)
        
    def generate_customers(
        self,
        num_customers: int,
        start_date: str = "2015-01-01",
        end_date: str = "2023-12-31"
    ) -> pd.DataFrame:
        """
        Generate customer data
        
        Args:
            num_customers: Number of customers to generate
            start_date: Start date for registration dates
            end_date: End date for registration dates
            
        Returns:
            DataFrame with customer data
        """
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        date_range = (end - start).days
        
        customers = []
        for i in range(num_customers):
            registration_date = start + timedelta(days=random.randint(0, date_range))
            customer = {
                'customer_id': i + 1,
                'customer_name': self.fake.name(),
                'email': self.fake.email(),
                'phone': self.fake.phone_number(),
                'address': self.fake.street_address(),
                'city': self.fake.city(),
                'state': self.fake.state(),
                'country': self.fake.country(),
                'postal_code': self.fake.postcode(),
                'registration_date': registration_date.strftime("%Y-%m-%d"),
                'customer_segment': random.choice(['VIP', 'Gold', 'Silver', 'Bronze']),
                'is_active': random.choice([True, False], weights=[0.9, 0.1])
            }
            customers.append(customer)
            
        return pd.DataFrame(customers)
    
    def save_to_csv(self, df: pd.DataFrame, filepath: str):
        """Save DataFrame to CSV file"""
        df.to_csv(filepath, index=False)
        print(f"Saved {len(df)} customers to {filepath}")
        
    def save_to_parquet(self, df: pd.DataFrame, filepath: str):
        """Save DataFrame to Parquet file"""
        df.to_parquet(filepath, index=False, compression='snappy')
        print(f"Saved {len(df)} customers to {filepath}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate customer data')
    parser.add_argument('--records', type=int, default=10000, help='Number of customers')
    parser.add_argument('--format', choices=['csv', 'parquet'], default='parquet')
    parser.add_argument('--output', default='data/customers', help='Output path')
    
    args = parser.parse_args()
    
    generator = CustomerDataGenerator()
    df = generator.generate_customers(args.records)
    
    if args.format == 'csv':
        generator.save_to_csv(df, f"{args.output}.csv")
    else:
        generator.save_to_parquet(df, f"{args.output}.parquet")
