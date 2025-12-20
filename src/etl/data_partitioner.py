"""
Data Partitioner
Partition data by date, region, or other dimensions for efficient querying
"""

import pandas as pd
import pyarrow.parquet as pq
from pathlib import Path
from datetime import datetime
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)


class DataPartitioner:
    """Partition data for efficient storage and querying"""
    
    def __init__(self, output_base_path: str):
        """
        Initialize data partitioner
        
        Args:
            output_base_path: Base directory for partitioned data
        """
        self.output_base_path = Path(output_base_path)
        self.output_base_path.mkdir(parents=True, exist_ok=True)
        
    def partition_by_date(
        self,
        df: pd.DataFrame,
        date_column: str,
        partition_levels: List[str] = ['year', 'month'],
        output_format: str = 'parquet'
    ) -> int:
        """
        Partition data by date
        
        Args:
            df: Input DataFrame
            date_column: Column name containing date values
            partition_levels: List of partition levels (year, month, day)
            output_format: Output file format (parquet or csv)
            
        Returns:
            Number of partitions created
        """
        # Convert to datetime if needed
        df[date_column] = pd.to_datetime(df[date_column])
        
        # Extract partition columns
        if 'year' in partition_levels:
            df['year'] = df[date_column].dt.year
        if 'month' in partition_levels:
            df['month'] = df[date_column].dt.month
        if 'day' in partition_levels:
            df['day'] = df[date_column].dt.day
            
        # Group by partition columns
        partition_cols = [col for col in partition_levels if col in df.columns]
        groups = df.groupby(partition_cols)
        
        partition_count = 0
        for name, group in groups:
            # Build partition path
            if isinstance(name, tuple):
                partition_path = self.output_base_path
                for level, value in zip(partition_cols, name):
                    partition_path = partition_path / f"{level}={value}"
            else:
                partition_path = self.output_base_path / f"{partition_cols[0]}={name}"
                
            partition_path.mkdir(parents=True, exist_ok=True)
            
            # Remove partition columns from data
            output_df = group.drop(columns=partition_cols, errors='ignore')
            
            # Save partition
            if output_format == 'parquet':
                output_file = partition_path / f"data_{partition_count}.parquet"
                output_df.to_parquet(output_file, index=False, compression='snappy')
            else:
                output_file = partition_path / f"data_{partition_count}.csv"
                output_df.to_csv(output_file, index=False)
                
            partition_count += 1
            logger.info(f"Created partition: {partition_path}")
            
        return partition_count
        
    def partition_by_column(
        self,
        df: pd.DataFrame,
        partition_column: str,
        output_format: str = 'parquet'
    ) -> int:
        """
        Partition data by a categorical column
        
        Args:
            df: Input DataFrame
            partition_column: Column to partition by
            output_format: Output file format
            
        Returns:
            Number of partitions created
        """
        groups = df.groupby(partition_column)
        
        partition_count = 0
        for name, group in groups:
            partition_path = self.output_base_path / f"{partition_column}={name}"
            partition_path.mkdir(parents=True, exist_ok=True)
            
            # Remove partition column from data
            output_df = group.drop(columns=[partition_column])
            
            # Save partition
            if output_format == 'parquet':
                output_file = partition_path / f"data.parquet"
                output_df.to_parquet(output_file, index=False, compression='snappy')
            else:
                output_file = partition_path / f"data.csv"
                output_df.to_csv(output_file, index=False)
                
            partition_count += 1
            logger.info(f"Created partition: {partition_path}")
            
        return partition_count
        
    def partition_by_hash(
        self,
        df: pd.DataFrame,
        hash_column: str,
        num_partitions: int,
        output_format: str = 'parquet'
    ) -> int:
        """
        Partition data by hash of a column
        
        Args:
            df: Input DataFrame
            hash_column: Column to hash for partitioning
            num_partitions: Number of partitions to create
            output_format: Output file format
            
        Returns:
            Number of partitions created
        """
        # Calculate hash partition
        df['partition_id'] = df[hash_column].apply(hash) % num_partitions
        
        groups = df.groupby('partition_id')
        
        partition_count = 0
        for name, group in groups:
            partition_path = self.output_base_path / f"partition={name}"
            partition_path.mkdir(parents=True, exist_ok=True)
            
            # Remove partition column
            output_df = group.drop(columns=['partition_id'])
            
            # Save partition
            if output_format == 'parquet':
                output_file = partition_path / f"data.parquet"
                output_df.to_parquet(output_file, index=False, compression='snappy')
            else:
                output_file = partition_path / f"data.csv"
                output_df.to_csv(output_file, index=False)
                
            partition_count += 1
            
        return partition_count


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Partition data')
    parser.add_argument('--input', required=True, help='Input parquet or CSV file')
    parser.add_argument('--output', required=True, help='Output directory')
    parser.add_argument('--column', required=True, help='Column to partition by')
    parser.add_argument('--type', choices=['date', 'column', 'hash'], default='date')
    parser.add_argument('--format', choices=['parquet', 'csv'], default='parquet')
    
    args = parser.parse_args()
    
    # Read input file
    if args.input.endswith('.parquet'):
        df = pd.read_parquet(args.input)
    else:
        df = pd.read_csv(args.input)
        
    partitioner = DataPartitioner(args.output)
    
    if args.type == 'date':
        count = partitioner.partition_by_date(df, args.column, output_format=args.format)
    elif args.type == 'column':
        count = partitioner.partition_by_column(df, args.column, output_format=args.format)
    else:
        count = partitioner.partition_by_hash(df, args.column, 10, output_format=args.format)
        
    print(f"Created {count} partitions in {args.output}")
