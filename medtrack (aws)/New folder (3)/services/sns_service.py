from config import Config

class SNSService:
    def __init__(self):
        if Config.USE_LOCAL_STORAGE:
            self.use_local = True
        else:
            import boto3
            self.sns = boto3.client('sns', region_name=Config.AWS_REGION)
            self.topic_arn = Config.SNS_TOPIC_ARN
            self.use_local = False
    
    def send_appointment_confirmation(self, patient_email, doctor_name, date, time):
        message = f"Appointment Confirmed!\nDoctor: {doctor_name}\nDate: {date}\nTime: {time}"
        
        if self.use_local:
            print(f"[LOCAL MODE] Email notification: {message}")
            return True
        
        try:
            self.sns.publish(
                TopicArn=self.topic_arn,
                Subject='MedTrack: Appointment Confirmation',
                Message=message
            )
            return True
        except Exception as e:
            print(f"SNS Error: {str(e)}")
            return False
    
    def send_diagnosis_notification(self, patient_email, doctor_name):
        message = f"New diagnosis available from Dr. {doctor_name}. Please check your medical history."
        
        if self.use_local:
            print(f"[LOCAL MODE] Email notification: {message}")
            return True
        
        try:
            self.sns.publish(
                TopicArn=self.topic_arn,
                Subject='MedTrack: New Diagnosis Available',
                Message=message
            )
            return True
        except Exception as e:
            print(f"SNS Error: {str(e)}")
            return False
