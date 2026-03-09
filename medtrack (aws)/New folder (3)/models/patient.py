import uuid
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config

class Patient:
    def __init__(self):
        if Config.USE_LOCAL_STORAGE:
            from models.local_storage import LocalStorage
            self.storage = LocalStorage()
            self.table_name = Config.PATIENTS_TABLE
            self.use_local = True
        else:
            import boto3
            self.dynamodb = boto3.resource('dynamodb', region_name=Config.AWS_REGION)
            self.table = self.dynamodb.Table(Config.PATIENTS_TABLE)
            self.use_local = False
    
    def create(self, email, password, name, phone, dob):
        patient_id = str(uuid.uuid4())
        item = {
            'PatientID': patient_id,
            'Email': email,
            'Password': generate_password_hash(password),
            'Name': name,
            'Phone': phone,
            'DateOfBirth': dob,
            'MedicalHistory': []
        }
        
        if self.use_local:
            self.storage.put_item(self.table_name, item)
        else:
            self.table.put_item(Item=item)
        
        return patient_id
    
    def get_by_email(self, email):
        if self.use_local:
            items = self.storage.scan(self.table_name, 'Email', email)
            return items[0] if items else None
        else:
            response = self.table.scan(FilterExpression='Email = :email',
                                       ExpressionAttributeValues={':email': email})
            return response['Items'][0] if response['Items'] else None
    
    def get_by_id(self, patient_id):
        if self.use_local:
            return self.storage.get_item(self.table_name, 'PatientID', patient_id)
        else:
            response = self.table.get_item(Key={'PatientID': patient_id})
            return response.get('Item')
    
    def verify_password(self, stored_password, provided_password):
        return check_password_hash(stored_password, provided_password)
