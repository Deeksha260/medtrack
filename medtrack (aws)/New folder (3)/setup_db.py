import boto3
from config import Config

def create_tables():
    dynamodb = boto3.resource('dynamodb', region_name=Config.AWS_REGION)
    
    tables = [
        {
            'TableName': Config.PATIENTS_TABLE,
            'KeySchema': [{'AttributeName': 'PatientID', 'KeyType': 'HASH'}],
            'AttributeDefinitions': [{'AttributeName': 'PatientID', 'AttributeType': 'S'}],
            'BillingMode': 'PAY_PER_REQUEST'
        },
        {
            'TableName': Config.DOCTORS_TABLE,
            'KeySchema': [{'AttributeName': 'DoctorID', 'KeyType': 'HASH'}],
            'AttributeDefinitions': [{'AttributeName': 'DoctorID', 'AttributeType': 'S'}],
            'BillingMode': 'PAY_PER_REQUEST'
        },
        {
            'TableName': Config.APPOINTMENTS_TABLE,
            'KeySchema': [{'AttributeName': 'AppointmentID', 'KeyType': 'HASH'}],
            'AttributeDefinitions': [{'AttributeName': 'AppointmentID', 'AttributeType': 'S'}],
            'BillingMode': 'PAY_PER_REQUEST'
        },
        {
            'TableName': Config.DIAGNOSES_TABLE,
            'KeySchema': [{'AttributeName': 'DiagnosisID', 'KeyType': 'HASH'}],
            'AttributeDefinitions': [{'AttributeName': 'DiagnosisID', 'AttributeType': 'S'}],
            'BillingMode': 'PAY_PER_REQUEST'
        }
    ]
    
    for table_config in tables:
        try:
            table = dynamodb.create_table(**table_config)
            print(f"Creating table {table_config['TableName']}...")
            table.wait_until_exists()
            print(f"Table {table_config['TableName']} created successfully!")
        except Exception as e:
            print(f"Error creating {table_config['TableName']}: {str(e)}")

if __name__ == '__main__':
    create_tables()
