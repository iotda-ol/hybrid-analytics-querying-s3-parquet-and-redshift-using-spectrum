"""
S3 Uploader
Upload data files to Amazon S3 with proper partitioning
"""

import boto3
from pathlib import Path
from typing import Optional, Dict
import logging

logger = logging.getLogger(__name__)


class S3Uploader:
    """Upload and manage data in Amazon S3"""
    
    def __init__(self, bucket_name: str, region: str = 'us-east-1'):
        """
        Initialize S3 uploader
        
        Args:
            bucket_name: S3 bucket name
            region: AWS region
        """
        self.bucket_name = bucket_name
        self.s3_client = boto3.client('s3', region_name=region)
        self.s3_resource = boto3.resource('s3', region_name=region)
        
    def upload_file(
        self,
        local_path: str,
        s3_key: str,
        metadata: Optional[Dict[str, str]] = None
    ) -> bool:
        """
        Upload a file to S3
        
        Args:
            local_path: Local file path
            s3_key: S3 object key
            metadata: Optional metadata to attach to the object
            
        Returns:
            True if successful, False otherwise
        """
        try:
            extra_args = {}
            if metadata:
                extra_args['Metadata'] = metadata
                
            self.s3_client.upload_file(
                local_path,
                self.bucket_name,
                s3_key,
                ExtraArgs=extra_args
            )
            logger.info(f"Uploaded {local_path} to s3://{self.bucket_name}/{s3_key}")
            return True
        except Exception as e:
            logger.error(f"Failed to upload {local_path}: {str(e)}")
            return False
            
    def upload_directory(
        self,
        local_dir: str,
        s3_prefix: str,
        pattern: str = "*"
    ) -> int:
        """
        Upload all files in a directory to S3
        
        Args:
            local_dir: Local directory path
            s3_prefix: S3 key prefix
            pattern: File pattern to match (e.g., "*.parquet")
            
        Returns:
            Number of files uploaded
        """
        local_path = Path(local_dir)
        files = list(local_path.glob(pattern))
        
        uploaded = 0
        for file_path in files:
            if file_path.is_file():
                relative_path = file_path.relative_to(local_path)
                s3_key = f"{s3_prefix}/{relative_path}"
                
                if self.upload_file(str(file_path), s3_key):
                    uploaded += 1
                    
        logger.info(f"Uploaded {uploaded} files from {local_dir}")
        return uploaded
        
    def list_objects(self, prefix: str) -> list:
        """
        List objects in S3 with given prefix
        
        Args:
            prefix: S3 key prefix
            
        Returns:
            List of object keys
        """
        try:
            response = self.s3_client.list_objects_v2(
                Bucket=self.bucket_name,
                Prefix=prefix
            )
            
            if 'Contents' in response:
                return [obj['Key'] for obj in response['Contents']]
            return []
        except Exception as e:
            logger.error(f"Failed to list objects: {str(e)}")
            return []
            
    def delete_objects(self, prefix: str) -> bool:
        """
        Delete all objects with given prefix
        
        Args:
            prefix: S3 key prefix
            
        Returns:
            True if successful
        """
        try:
            bucket = self.s3_resource.Bucket(self.bucket_name)
            bucket.objects.filter(Prefix=prefix).delete()
            logger.info(f"Deleted objects with prefix: {prefix}")
            return True
        except Exception as e:
            logger.error(f"Failed to delete objects: {str(e)}")
            return False


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Upload files to S3')
    parser.add_argument('--bucket', required=True, help='S3 bucket name')
    parser.add_argument('--local', required=True, help='Local file or directory')
    parser.add_argument('--prefix', required=True, help='S3 key prefix')
    parser.add_argument('--pattern', default='*', help='File pattern for directory upload')
    
    args = parser.parse_args()
    
    uploader = S3Uploader(args.bucket)
    
    local_path = Path(args.local)
    if local_path.is_file():
        uploader.upload_file(str(local_path), f"{args.prefix}/{local_path.name}")
    elif local_path.is_dir():
        uploader.upload_directory(str(local_path), args.prefix, args.pattern)
    else:
        print(f"Error: {args.local} is not a valid file or directory")
