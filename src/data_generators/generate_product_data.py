"""
Product Data Generator
Generates realistic product dimension data
"""

import random
from typing import List
import pandas as pd


class ProductDataGenerator:
    """Generate realistic product catalog data"""
    
    CATEGORIES = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 
                  'Toys', 'Food & Beverage', 'Beauty', 'Automotive', 'Office']
    
    BRANDS = ['BrandA', 'BrandB', 'BrandC', 'BrandD', 'BrandE',
              'BrandF', 'BrandG', 'BrandH', 'BrandI', 'BrandJ']
    
    def __init__(self, seed: int = 42):
        """Initialize the generator"""
        random.seed(seed)
        
    def generate_products(self, num_products: int) -> pd.DataFrame:
        """
        Generate product data
        
        Args:
            num_products: Number of products to generate
            
        Returns:
            DataFrame with product data
        """
        products = []
        for i in range(num_products):
            category = random.choice(self.CATEGORIES)
            product = {
                'product_id': i + 1,
                'product_name': f"{category} Product {i + 1}",
                'category': category,
                'subcategory': f"{category} Sub-{random.randint(1, 5)}",
                'brand': random.choice(self.BRANDS),
                'price': round(random.uniform(5.0, 2000.0), 2),
                'cost': 0,  # Will be calculated
                'weight': round(random.uniform(0.1, 50.0), 2),
                'dimensions': f"{random.randint(5, 50)}x{random.randint(5, 50)}x{random.randint(5, 50)}",
                'in_stock': random.choice([True, False], weights=[0.85, 0.15]),
                'stock_quantity': random.randint(0, 1000)
            }
            # Cost is 60-80% of price
            product['cost'] = round(product['price'] * random.uniform(0.6, 0.8), 2)
            products.append(product)
            
        return pd.DataFrame(products)
    
    def save_to_csv(self, df: pd.DataFrame, filepath: str):
        """Save DataFrame to CSV file"""
        df.to_csv(filepath, index=False)
        print(f"Saved {len(df)} products to {filepath}")
        
    def save_to_parquet(self, df: pd.DataFrame, filepath: str):
        """Save DataFrame to Parquet file"""
        df.to_parquet(filepath, index=False, compression='snappy')
        print(f"Saved {len(df)} products to {filepath}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Generate product data')
    parser.add_argument('--records', type=int, default=1000, help='Number of products')
    parser.add_argument('--format', choices=['csv', 'parquet'], default='parquet')
    parser.add_argument('--output', default='data/products', help='Output path')
    
    args = parser.parse_args()
    
    generator = ProductDataGenerator()
    df = generator.generate_products(args.records)
    
    if args.format == 'csv':
        generator.save_to_csv(df, f"{args.output}.csv")
    else:
        generator.save_to_parquet(df, f"{args.output}.parquet")
