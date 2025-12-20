"""
Redshift Loader
Load data from S3 to Amazon Redshift
"""

import psycopg2
from typing import Optional, Dict, List
import logging

logger = logging.getLogger(__name__)


class RedshiftLoader:
    """Load data into Amazon Redshift from S3"""
    
    def __init__(
        self,
        host: str,
        database: str,
        user: str,
        password: str,
        port: int = 5439
    ):
        """
        Initialize Redshift connection
        
        Args:
            host: Redshift cluster endpoint
            database: Database name
            user: Database user
            password: Database password
            port: Database port
        """
        self.connection_params = {
            'host': host,
            'database': database,
            'user': user,
            'password': password,
            'port': port
        }
        self.conn = None
        
    def connect(self):
        """Establish connection to Redshift"""
        try:
            self.conn = psycopg2.connect(**self.connection_params)
            logger.info("Connected to Redshift")
        except Exception as e:
            logger.error(f"Failed to connect to Redshift: {str(e)}")
            raise
            
    def disconnect(self):
        """Close Redshift connection"""
        if self.conn:
            self.conn.close()
            logger.info("Disconnected from Redshift")
            
    def execute_query(self, query: str, params: Optional[tuple] = None):
        """
        Execute SQL query
        
        Args:
            query: SQL query to execute
            params: Query parameters
        """
        if not self.conn:
            self.connect()
            
        try:
            with self.conn.cursor() as cursor:
                cursor.execute(query, params)
                self.conn.commit()
                logger.info(f"Executed query: {query[:100]}...")
        except Exception as e:
            self.conn.rollback()
            logger.error(f"Query failed: {str(e)}")
            raise
            
    def copy_from_s3(
        self,
        table: str,
        s3_path: str,
        iam_role: str,
        format: str = 'PARQUET',
        options: Optional[Dict[str, str]] = None
    ):
        """
        Load data from S3 using COPY command
        
        Args:
            table: Target table name
            s3_path: S3 path to data files
            iam_role: IAM role ARN for S3 access
            format: Data format (PARQUET, CSV, JSON)
            options: Additional COPY options
        """
        copy_query = f"""
            COPY {table}
            FROM '{s3_path}'
            IAM_ROLE '{iam_role}'
            FORMAT AS {format}
        """
        
        if options:
            for key, value in options.items():
                copy_query += f"\n{key} {value}"
                
        self.execute_query(copy_query)
        logger.info(f"Loaded data from {s3_path} to {table}")
        
    def create_table(
        self,
        schema: str,
        table: str,
        columns: List[Dict[str, str]],
        dist_key: Optional[str] = None,
        sort_key: Optional[List[str]] = None,
        dist_style: str = 'AUTO'
    ):
        """
        Create a table in Redshift
        
        Args:
            schema: Schema name
            table: Table name
            columns: List of column definitions
            dist_key: Distribution key column
            sort_key: Sort key columns
            dist_style: Distribution style (AUTO, EVEN, KEY, ALL)
        """
        column_defs = []
        for col in columns:
            col_def = f"{col['name']} {col['type']}"
            if col.get('nullable', True) == False:
                col_def += " NOT NULL"
            if col.get('primary_key', False):
                col_def += " PRIMARY KEY"
            column_defs.append(col_def)
            
        create_query = f"""
            CREATE TABLE IF NOT EXISTS {schema}.{table} (
                {', '.join(column_defs)}
            )
        """
        
        if dist_style == 'KEY' and dist_key:
            create_query += f"\nDISTSTYLE KEY DISTKEY ({dist_key})"
        else:
            create_query += f"\nDISTSTYLE {dist_style}"
            
        if sort_key:
            create_query += f"\nSORTKEY ({', '.join(sort_key)})"
            
        self.execute_query(create_query)
        logger.info(f"Created table {schema}.{table}")
        
    def truncate_table(self, schema: str, table: str):
        """Truncate a table"""
        self.execute_query(f"TRUNCATE TABLE {schema}.{table}")
        logger.info(f"Truncated table {schema}.{table}")
        
    def vacuum_table(self, schema: str, table: str):
        """Run VACUUM on a table"""
        self.execute_query(f"VACUUM {schema}.{table}")
        logger.info(f"Vacuumed table {schema}.{table}")
        
    def analyze_table(self, schema: str, table: str):
        """Run ANALYZE on a table"""
        self.execute_query(f"ANALYZE {schema}.{table}")
        logger.info(f"Analyzed table {schema}.{table}")


if __name__ == "__main__":
    import argparse
    import os
    
    parser = argparse.ArgumentParser(description='Load data to Redshift')
    parser.add_argument('--host', required=True, help='Redshift host')
    parser.add_argument('--database', required=True, help='Database name')
    parser.add_argument('--user', required=True, help='Database user')
    parser.add_argument('--table', required=True, help='Target table')
    parser.add_argument('--s3-path', required=True, help='S3 path to data')
    parser.add_argument('--iam-role', required=True, help='IAM role ARN')
    parser.add_argument('--format', default='PARQUET', choices=['PARQUET', 'CSV', 'JSON'])
    
    args = parser.parse_args()
    
    password = os.environ.get('REDSHIFT_PASSWORD')
    if not password:
        raise ValueError("REDSHIFT_PASSWORD environment variable required")
        
    loader = RedshiftLoader(
        host=args.host,
        database=args.database,
        user=args.user,
        password=password
    )
    
    loader.connect()
    loader.copy_from_s3(
        table=args.table,
        s3_path=args.s3_path,
        iam_role=args.iam_role,
        format=args.format
    )
    loader.disconnect()
