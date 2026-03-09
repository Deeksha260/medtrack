#!/usr/bin/env python3
"""Script to setup SNS topic and subscriptions"""

import boto3
from config import Config

def setup_sns():
    sns = boto3.client('sns', region_name=Config.AWS_REGION)
    
    # Create SNS topic
    response = sns.create_topic(Name='MedTrack-Notifications')
    topic_arn = response['TopicArn']
    
    print(f"SNS Topic created: {topic_arn}")
    print("\nAdd this to your .env file:")
    print(f"SNS_TOPIC_ARN={topic_arn}")
    
    # Subscribe email (optional)
    email = input("\nEnter email to subscribe (or press Enter to skip): ")
    if email:
        sns.subscribe(
            TopicArn=topic_arn,
            Protocol='email',
            Endpoint=email
        )
        print(f"Subscription request sent to {email}. Check your email to confirm.")

if __name__ == '__main__':
    setup_sns()
