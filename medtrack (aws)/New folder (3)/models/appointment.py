import uuid
from datetime import datetime
from config import Config

class Appointment:
    def __init__(self):
        if Config.USE_LOCAL_STORAGE:
            from models.local_storage import LocalStorage
            self.storage = LocalStorage()
            self.table_name = Config.APPOINTMENTS_TABLE
            self.use_local = True
        else:
            import boto3
            self.dynamodb = boto3.resource('dynamodb', region_name=Config.AWS_REGION)
            self.table = self.dynamodb.Table(Config.APPOINTMENTS_TABLE)
            self.use_local = False
    
    def create(self, patient_id, doctor_id, appointment_date, appointment_time, reason):
        appointment_id = str(uuid.uuid4())
        item = {
            'AppointmentID': appointment_id,
            'PatientID': patient_id,
            'DoctorID': doctor_id,
            'Date': appointment_date,
            'Time': appointment_time,
            'Reason': reason,
            'Status': 'Scheduled',
            'CreatedAt': datetime.now().isoformat()
        }
        
        if self.use_local:
            self.storage.put_item(self.table_name, item)
        else:
            self.table.put_item(Item=item)
        
        return appointment_id
    
    def get_by_patient(self, patient_id):
        if self.use_local:
            return self.storage.scan(self.table_name, 'PatientID', patient_id)
        else:
            response = self.table.scan(FilterExpression='PatientID = :pid',
                                       ExpressionAttributeValues={':pid': patient_id})
            return response.get('Items', [])
    
    def get_by_doctor(self, doctor_id):
        if self.use_local:
            return self.storage.scan(self.table_name, 'DoctorID', doctor_id)
        else:
            response = self.table.scan(FilterExpression='DoctorID = :did',
                                       ExpressionAttributeValues={':did': doctor_id})
            return response.get('Items', [])
    
    def get_by_id(self, appointment_id):
        if self.use_local:
            return self.storage.get_item(self.table_name, 'AppointmentID', appointment_id)
        else:
            response = self.table.get_item(Key={'AppointmentID': appointment_id})
            return response.get('Item')
