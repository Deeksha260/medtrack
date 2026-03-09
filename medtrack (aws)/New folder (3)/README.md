# MedTrack: AWS Cloud-Enabled Healthcare Management System

A cloud-powered healthcare management platform built with Flask and AWS services.

## Features
- Patient & Doctor authentication
- Appointment booking and scheduling
- Diagnosis submission and medical history
- AWS SNS notifications
- IAM-based access control
- DynamoDB data storage

## Tech Stack
- Flask (Web Framework)
- AWS EC2 (Hosting)
- AWS DynamoDB (Database)
- AWS SNS (Notifications)
- AWS IAM (Access Control)
- AWS CloudWatch (Monitoring)

## Setup

### Prerequisites
- Python 3.8+
- AWS Account with configured credentials
- boto3 installed

### Installation
```bash
pip install -r requirements.txt
```

### Configuration
1. Set up AWS credentials in `~/.aws/credentials`
2. Configure environment variables in `.env`
3. Run DynamoDB table setup: `python setup_db.py`

### Run Locally
```bash
python app.py
```

### Deploy to EC2
See `deployment/deploy.md` for detailed instructions.

## Project Structure
```
medtrack/
├── app.py                 # Main Flask application
├── config.py             # Configuration
├── requirements.txt      # Dependencies
├── setup_db.py          # DynamoDB setup
├── models/              # Data models
├── routes/              # Route handlers
├── services/            # AWS service integrations
├── templates/           # HTML templates
├── static/              # CSS, JS files
└── deployment/          # Deployment scripts
```
