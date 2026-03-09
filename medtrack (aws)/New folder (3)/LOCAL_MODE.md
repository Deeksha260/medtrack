# 🎉 Local Development Mode - No AWS Required!

## ✅ Problem Fixed!

The "Unable to locate credentials" error has been resolved. MedTrack now runs in **Local Storage Mode** by default, which means:

- ✅ No AWS credentials needed
- ✅ No DynamoDB setup required
- ✅ No SNS configuration needed
- ✅ Full functionality works locally
- ✅ Data stored in local JSON files

## 🚀 Quick Start

1. **Application is already running at:** http://localhost:5000

2. **Sample doctor account created:**
   - Email: `doctor@medtrack.com`
   - Password: `doctor123`

3. **Try it now:**
   - Register as a patient
   - Login as the doctor
   - Book appointments
   - Submit diagnoses
   - View medical history

## 📁 How It Works

### Local Storage Mode (Default)
- Data stored in `local_data/` folder as JSON files
- No AWS services required
- Perfect for development and testing
- Email notifications printed to console

### AWS Mode (Production)
To switch to AWS mode:
1. Set `USE_LOCAL_STORAGE=false` in `.env`
2. Configure AWS credentials
3. Run `python setup_db.py` to create DynamoDB tables
4. Update SNS_TOPIC_ARN in `.env`

## 🔧 Configuration

Edit `.env` file:

```env
# Local Mode (No AWS needed)
USE_LOCAL_STORAGE=true

# AWS Mode (Requires credentials)
USE_LOCAL_STORAGE=false
```

## 📊 Data Storage

In local mode, data is stored in:
```
local_data/
├── MedTrack-Patients.json
├── MedTrack-Doctors.json
├── MedTrack-Appointments.json
└── MedTrack-Diagnoses.json
```

## 🧪 Testing

### Register a Patient
1. Go to http://localhost:5000
2. Click "Register" under Patient Portal
3. Fill in the form and submit

### Login as Doctor
1. Go to http://localhost:5000
2. Click "Doctor Login"
3. Use: `doctor@medtrack.com` / `doctor123`

### Book an Appointment
1. Login as patient
2. Click "Book New Appointment"
3. Select Dr. John Smith
4. Choose date, time, and reason

### Submit Diagnosis
1. Login as doctor
2. View appointments
3. Click "Submit Diagnosis"
4. Enter diagnosis and prescription

## 🎯 Features Working

✅ Patient Registration & Login
✅ Doctor Login
✅ Appointment Booking
✅ Diagnosis Submission
✅ Medical History Viewing
✅ Session Management
✅ Notifications (console output)

## 🔄 Reset Data

To start fresh, simply delete the `local_data/` folder:

```bash
# Windows
rmdir /s /q local_data

# Then restart the app and run:
python add_sample_data.py
```

## 🚀 Production Deployment

When ready for production:
1. Set `USE_LOCAL_STORAGE=false`
2. Follow `deployment/deploy.md` for AWS setup
3. Configure IAM roles and security groups
4. Deploy to EC2

## 💡 Tips

- Local mode is perfect for development
- Data persists between restarts
- No internet connection needed
- Fast and simple testing
- Switch to AWS mode anytime

Enjoy building with MedTrack! 🏥
