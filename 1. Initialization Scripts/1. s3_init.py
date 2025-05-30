import boto3
from botocore.exceptions import ClientError, NoCredentialsError

def create_bucket(bucket_name, region=None):
    s3 = boto3.client('s3', region_name=region)
    try:
        if region == None or region == 'us-east-1':
            s3.create_bucket(Bucket=bucket_name)
        else:
            s3.create_bucket(
                Bucket=bucket_name,
                CreateBucketConfiguration={'LocationConstraint': region}
            )
        print(f"Bucket '{bucket_name}' created.")
    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'BucketAlreadyOwnedByYou':
            print(f"Bucket '{bucket_name}' already exists and owned by you.")
        elif error_code == 'BucketAlreadyExists':
            print(f"Bucket '{bucket_name}' already exists and owned by someone else. Choose a different name.")
            raise
        else:
            print(f"Unexpected error: {e}")
            raise

def upload_to_s3(local_file, bucket, s3_file, region=None):
    s3 = boto3.client('s3', region_name=region)
    try:
        s3.upload_file(local_file, bucket, s3_file)
        print(f"Upload Successful: s3://{bucket}/{s3_file}")
    except FileNotFoundError:
        print(f"The file {local_file} was not found")
    except NoCredentialsError:
        print("AWS credentials not available")

if __name__ == "__main__":
    local_file = "cleaned_job_postings.parquet"    
    bucket = "linkedin-data-bucket-30123"   
    region = "us-east-1"                        
    s3_file = "linkedin_data/cleaned_job_postings.parquet"  

    create_bucket(bucket, region)
    upload_to_s3(local_file, bucket, s3_file, region)
