"""
Data Format Converter
Convert between CSV and Parquet formats
"""

import pandas as pd
import pyarrow.parquet as pq
import pyarrow as pa
from pathlib import Path


class DataConverter:
    """Convert data between different formats"""
    
    @staticmethod
    def csv_to_parquet(
        csv_path: str,
        parquet_path: str,
        compression: str = 'snappy',
        chunk_size: int = 100000
    ):
        """
        Convert CSV to Parquet format
        
        Args:
            csv_path: Input CSV file path
            parquet_path: Output Parquet file path
            compression: Compression algorithm (snappy, gzip, brotli)
            chunk_size: Number of rows to process at once
        """
        # Read CSV in chunks for large files
        chunks = pd.read_csv(csv_path, chunksize=chunk_size)
        
        first_chunk = True
        for chunk in chunks:
            table = pa.Table.from_pandas(chunk)
            
            if first_chunk:
                pqwriter = pq.ParquetWriter(parquet_path, table.schema, compression=compression)
                first_chunk = False
                
            pqwriter.write_table(table)
            
        pqwriter.close()
        print(f"Converted {csv_path} to {parquet_path}")
        
    @staticmethod
    def parquet_to_csv(parquet_path: str, csv_path: str):
        """
        Convert Parquet to CSV format
        
        Args:
            parquet_path: Input Parquet file path
            csv_path: Output CSV file path
        """
        df = pd.read_parquet(parquet_path)
        df.to_csv(csv_path, index=False)
        print(f"Converted {parquet_path} to {csv_path}")
        
    @staticmethod
    def optimize_parquet(
        input_path: str,
        output_path: str,
        compression: str = 'snappy',
        row_group_size: int = 100000
    ):
        """
        Optimize Parquet file for better query performance
        
        Args:
            input_path: Input Parquet file
            output_path: Output optimized Parquet file
            compression: Compression algorithm
            row_group_size: Number of rows per row group
        """
        df = pd.read_parquet(input_path)
        
        df.to_parquet(
            output_path,
            compression=compression,
            row_group_size=row_group_size,
            index=False
        )
        print(f"Optimized {input_path} to {output_path}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Convert data formats')
    parser.add_argument('--input', required=True, help='Input file path')
    parser.add_argument('--output', required=True, help='Output file path')
    parser.add_argument('--compression', default='snappy', choices=['snappy', 'gzip', 'brotli'])
    
    args = parser.parse_args()
    
    converter = DataConverter()
    
    input_ext = Path(args.input).suffix.lower()
    output_ext = Path(args.output).suffix.lower()
    
    if input_ext == '.csv' and output_ext == '.parquet':
        converter.csv_to_parquet(args.input, args.output, args.compression)
    elif input_ext == '.parquet' and output_ext == '.csv':
        converter.parquet_to_csv(args.input, args.output)
    else:
        print(f"Unsupported conversion: {input_ext} to {output_ext}")
