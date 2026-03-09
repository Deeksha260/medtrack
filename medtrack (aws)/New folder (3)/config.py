import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key')
    AWS_REGION = os.getenv('AWS_REGION', 'us-east-1')
    
    # DynamoDB Tables
    PATIENTS_TABLE = os.getenv('DYNAMODB_TABLE_PATIENTS', 'MedTrack-Patients')
    DOCTORS_TABLE = os.getenv('DYNAMODB_TABLE_DOCTORS', 'MedTrack-Doctors')
    APPOINTMENTS_TABLE = os.getenv('DYNAMODB_TABLE_APPOINTMENTS', 'MedTrack-Appointments')
    DIAGNOSES_TABLE = os.getenv('DYNAMODB_TABLE_DIAGNOSES', 'MedTrack-Diagnoses')
    
    # SNS
    SNS_TOPIC_ARN = os.getenv('SNS_TOPIC_ARN', '')
    
    # Flask
    DEBUG = os.getenv('FLASK_ENV') == 'development'
    
    # Local Development Mode (no AWS credentials needed)
    USE_LOCAL_STORAGE = os.getenv('USE_LOCAL_STORAGE', 'true').lower() == 'true'
