# MedTrack Deployment Guide

## Prerequisites
- AWS Account with appropriate permissions
- EC2 instance (Amazon Linux 2 or Ubuntu)
- Security groups configured (ports 80, 443, 22)
- Domain name (optional, for Route 53)

## Step 1: Launch EC2 Instance

1. Launch an EC2 instance (t2.micro or larger)
2. Choose Amazon Linux 2 AMI
3. Configure security group:
   - SSH (22) - Your IP
   - HTTP (80) - 0.0.0.0/0
   - HTTPS (443) - 0.0.0.0/0

## Step 2: Connect and Setup

```bash
ssh -i your-key.pem ec2-user@your-instance-ip
```

## Step 3: Install Dependencies

```bash
sudo yum update -y
sudo yum install python3 python3-pip git nginx -y
sudo pip3 install virtualenv
```

## Step 4: Clone and Setup Application

```bash
git clone <your-repo-url> medtrack
cd medtrack
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Step 5: Configure Environment

```bash
cp .env.example .env
nano .env
```

Update with your AWS credentials and configuration.

## Step 6: Setup DynamoDB Tables

```bash
python setup_db.py
```

## Step 7: Configure IAM Role

Attach an IAM role to your EC2 instance with policies:
- DynamoDBFullAccess
- SNSFullAccess
- CloudWatchLogsFullAccess

## Step 8: Configure Gunicorn

Create `/etc/systemd/system/medtrack.service`:

```ini
[Unit]
Description=MedTrack Flask Application
After=network.target

[Service]
User=ec2-user
WorkingDirectory=/home/ec2-user/medtrack
Environment="PATH=/home/ec2-user/medtrack/venv/bin"
ExecStart=/home/ec2-user/medtrack/venv/bin/gunicorn --workers 3 --bind 0.0.0.0:8000 app:app

[Install]
WantedBy=multi-user.target
```

Start the service:
```bash
sudo systemctl start medtrack
sudo systemctl enable medtrack
```

## Step 9: Configure Nginx

Create `/etc/nginx/conf.d/medtrack.conf`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Restart Nginx:
```bash
sudo systemctl restart nginx
```

## Step 10: Setup CloudWatch Logging

Install CloudWatch agent and configure log groups for application monitoring.

## Step 11: Configure Route 53 (Optional)

1. Create hosted zone for your domain
2. Create A record pointing to EC2 elastic IP
3. Update SSL certificate using Let's Encrypt

## Monitoring

Access CloudWatch dashboard to monitor:
- Application logs
- DynamoDB metrics
- EC2 performance
- SNS delivery status

## Security Checklist

- [ ] IAM roles configured with least privilege
- [ ] Security groups restrict access
- [ ] Environment variables secured
- [ ] HTTPS enabled
- [ ] Regular backups configured
- [ ] CloudWatch alarms set up
