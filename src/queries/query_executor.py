"""
Query Executor
Execute queries against Redshift and Spectrum
"""

import psycopg2
import pandas as pd
from typing import Optional, List, Dict
import logging
import time

logger = logging.getLogger(__name__)


class QueryExecutor:
    """Execute and monitor Redshift queries"""
    
    def __init__(
        self,
        host: str,
        database: str,
        user: str,
        password: str,
        port: int = 5439
    ):
        """Initialize query executor"""
        self.connection_params = {
            'host': host,
            'database': database,
            'user': user,
            'password': password,
            'port': port
        }
        self.conn = None
        
    def connect(self):
        """Establish connection"""
        try:
            self.conn = psycopg2.connect(**self.connection_params)
            logger.info("Connected to Redshift")
        except Exception as e:
            logger.error(f"Connection failed: {str(e)}")
            raise
            
    def disconnect(self):
        """Close connection"""
        if self.conn:
            self.conn.close()
            logger.info("Disconnected from Redshift")
            
    def execute_query(
        self,
        query: str,
        return_df: bool = True
    ) -> Optional[pd.DataFrame]:
        """
        Execute a SELECT query
        
        Args:
            query: SQL query to execute
            return_df: Return results as DataFrame
            
        Returns:
            DataFrame with query results or None
        """
        if not self.conn:
            self.connect()
            
        start_time = time.time()
        
        try:
            if return_df:
                df = pd.read_sql_query(query, self.conn)
                execution_time = time.time() - start_time
                logger.info(f"Query executed in {execution_time:.2f}s, returned {len(df)} rows")
                return df
            else:
                with self.conn.cursor() as cursor:
                    cursor.execute(query)
                    execution_time = time.time() - start_time
                    logger.info(f"Query executed in {execution_time:.2f}s")
                return None
        except Exception as e:
            logger.error(f"Query failed: {str(e)}")
            raise
            
    def get_query_plan(self, query: str) -> pd.DataFrame:
        """
        Get query execution plan
        
        Args:
            query: SQL query
            
        Returns:
            DataFrame with query plan
        """
        explain_query = f"EXPLAIN {query}"
        return self.execute_query(explain_query)
        
    def get_running_queries(self) -> pd.DataFrame:
        """Get currently running queries"""
        query = """
            SELECT pid, user_name, starttime, query
            FROM stv_recents
            WHERE status = 'Running'
            ORDER BY starttime DESC
        """
        return self.execute_query(query)
        
    def get_query_history(self, limit: int = 10) -> pd.DataFrame:
        """
        Get recent query history
        
        Args:
            limit: Number of queries to return
            
        Returns:
            DataFrame with query history
        """
        query = f"""
            SELECT query, TRIM(querytxt) as sql_text,
                   starttime, endtime,
                   DATEDIFF(seconds, starttime, endtime) as duration_sec
            FROM stl_query
            WHERE userid > 1
            ORDER BY starttime DESC
            LIMIT {limit}
        """
        return self.execute_query(query)
        
    def cancel_query(self, pid: int) -> bool:
        """
        Cancel a running query
        
        Args:
            pid: Process ID of query to cancel
            
        Returns:
            True if successful
        """
        try:
            cancel_query = f"CANCEL {pid}"
            self.execute_query(cancel_query, return_df=False)
            logger.info(f"Cancelled query {pid}")
            return True
        except Exception as e:
            logger.error(f"Failed to cancel query: {str(e)}")
            return False


if __name__ == "__main__":
    import argparse
    import os
    
    parser = argparse.ArgumentParser(description='Execute Redshift query')
    parser.add_argument('--host', required=True, help='Redshift host')
    parser.add_argument('--database', required=True, help='Database name')
    parser.add_argument('--user', required=True, help='Database user')
    parser.add_argument('--query', required=True, help='SQL query to execute')
    parser.add_argument('--output', help='Output CSV file for results')
    
    args = parser.parse_args()
    
    password = os.environ.get('REDSHIFT_PASSWORD')
    if not password:
        raise ValueError("REDSHIFT_PASSWORD environment variable required")
        
    executor = QueryExecutor(
        host=args.host,
        database=args.database,
        user=args.user,
        password=password
    )
    
    executor.connect()
    df = executor.execute_query(args.query)
    
    if df is not None and args.output:
        df.to_csv(args.output, index=False)
        print(f"Results saved to {args.output}")
    elif df is not None:
        print(df)
        
    executor.disconnect()
