"""
Unit Tests for Data Generators
"""

import pytest
import pandas as pd
from pathlib import Path
import tempfile
import os

from src.data_generators.generate_sales_data import SalesDataGenerator
from src.data_generators.generate_customer_data import CustomerDataGenerator
from src.data_generators.generate_product_data import ProductDataGenerator


class TestSalesDataGenerator:
    """Test SalesDataGenerator class"""
    
    def test_generate_transactions(self):
        """Test generating sales transactions"""
        generator = SalesDataGenerator(seed=42)
        df = generator.generate_transactions(num_records=100)
        
        assert len(df) == 100
        assert 'transaction_id' in df.columns
        assert 'customer_id' in df.columns
        assert 'product_id' in df.columns
        assert 'amount' in df.columns
        
    def test_transaction_data_types(self):
        """Test data types of generated transactions"""
        generator = SalesDataGenerator(seed=42)
        df = generator.generate_transactions(num_records=10)
        
        assert df['transaction_id'].dtype in ['int64', 'int32']
        assert df['customer_id'].dtype in ['int64', 'int32']
        assert df['quantity'].dtype in ['int64', 'int32']
        assert df['amount'].dtype == 'float64'
        
    def test_save_to_csv(self):
        """Test saving to CSV"""
        generator = SalesDataGenerator(seed=42)
        df = generator.generate_transactions(num_records=10)
        
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, 'test.csv')
            generator.save_to_csv(df, filepath)
            
            assert os.path.exists(filepath)
            loaded_df = pd.read_csv(filepath)
            assert len(loaded_df) == 10
            
    def test_save_to_parquet(self):
        """Test saving to Parquet"""
        generator = SalesDataGenerator(seed=42)
        df = generator.generate_transactions(num_records=10)
        
        with tempfile.TemporaryDirectory() as tmpdir:
            filepath = os.path.join(tmpdir, 'test.parquet')
            generator.save_to_parquet(df, filepath)
            
            assert os.path.exists(filepath)
            loaded_df = pd.read_parquet(filepath)
            assert len(loaded_df) == 10


class TestCustomerDataGenerator:
    """Test CustomerDataGenerator class"""
    
    def test_generate_customers(self):
        """Test generating customer data"""
        generator = CustomerDataGenerator(seed=42)
        df = generator.generate_customers(num_customers=50)
        
        assert len(df) == 50
        assert 'customer_id' in df.columns
        assert 'customer_name' in df.columns
        assert 'email' in df.columns
        
    def test_customer_data_unique_ids(self):
        """Test customer IDs are unique"""
        generator = CustomerDataGenerator(seed=42)
        df = generator.generate_customers(num_customers=100)
        
        assert df['customer_id'].is_unique
        
    def test_customer_email_format(self):
        """Test email addresses are properly formatted"""
        generator = CustomerDataGenerator(seed=42)
        df = generator.generate_customers(num_customers=10)
        
        for email in df['email']:
            assert '@' in email
            assert '.' in email


class TestProductDataGenerator:
    """Test ProductDataGenerator class"""
    
    def test_generate_products(self):
        """Test generating product data"""
        generator = ProductDataGenerator(seed=42)
        df = generator.generate_products(num_products=20)
        
        assert len(df) == 20
        assert 'product_id' in df.columns
        assert 'product_name' in df.columns
        assert 'price' in df.columns
        
    def test_product_prices(self):
        """Test product prices are positive"""
        generator = ProductDataGenerator(seed=42)
        df = generator.generate_products(num_products=50)
        
        assert (df['price'] > 0).all()
        assert (df['cost'] > 0).all()
        assert (df['cost'] < df['price']).all()
        
    def test_product_categories(self):
        """Test products have valid categories"""
        generator = ProductDataGenerator(seed=42)
        df = generator.generate_products(num_products=100)
        
        valid_categories = ProductDataGenerator.CATEGORIES
        assert df['category'].isin(valid_categories).all()
