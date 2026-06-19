import os
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv

load_dotenv()

# AWS Configurations
AWS_REGION = os.getenv('AWS_REGION', 'us-east-1')
DYNAMODB_TABLE = os.getenv('DYNAMODB_TABLE', 'MedTrackAppointments')
S3_BUCKET = os.getenv('S3_BUCKET', 'medtrack-patient-files')

# Initialize clients
dynamodb = boto3.resource('dynamodb', region_name=AWS_REGION)
s3 = boto3.client('s3', region_name=AWS_REGION)

def get_table():
    return dynamodb.Table(DYNAMODB_TABLE)

def save_appointment(appointment_data):
    """Saves appointment data to DynamoDB."""
    table = get_table()
    try:
        table.put_item(Item=appointment_data)
        return True
    except ClientError as e:
        print(f"Error saving appointment: {e.response['Error']['Message']}")
        return False

def get_appointments(patient_id=None, doctor_id=None):
    """Retrieves appointments filtered by patient or doctor."""
    table = get_table()
    # Logic for scanning/querying goes here
    # For now, a simple placeholder
    return []

def upload_to_s3(file_path, object_name=None):
    """Uploads a file to an S3 bucket."""
    if object_name is None:
        object_name = os.path.basename(file_path)
    try:
        s3.upload_file(file_path, S3_BUCKET, object_name)
        return True
    except ClientError as e:
        print(f"Error uploading to S3: {e.response['Error']['Message']}")
        return False
