from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.appointment import Appointment
from models.diagnosis import Diagnosis
from models.doctor import Doctor
from services.sns_service import SNSService

patient_bp = Blueprint('patient', __name__, url_prefix='/patient')

def login_required(f):
    def wrapper(*args, **kwargs):
        if 'user_id' not in session or session.get('user_type') != 'patient':
            return redirect(url_for('auth.login_patient'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

@patient_bp.route('/dashboard')
@login_required
def dashboard():
    appointment = Appointment()
    appointments = appointment.get_by_patient(session['user_id'])
    return render_template('patient_dashboard.html', appointments=appointments)

@patient_bp.route('/book-appointment', methods=['GET', 'POST'])
@login_required
def book_appointment():
    if request.method == 'POST':
        appointment = Appointment()
        doctor = Doctor()
        try:
            appointment_id = appointment.create(
                patient_id=session['user_id'],
                doctor_id=request.form['doctor_id'],
                appointment_date=request.form['date'],
                appointment_time=request.form['time'],
                reason=request.form['reason']
            )
            
            doctor_info = doctor.get_by_id(request.form['doctor_id'])
            sns = SNSService()
            sns.send_appointment_confirmation(
                session.get('user_email', ''),
                doctor_info['Name'],
                request.form['date'],
                request.form['time']
            )
            
            flash('Appointment booked successfully!', 'success')
            return redirect(url_for('patient.dashboard'))
        except Exception as e:
            flash(f'Booking failed: {str(e)}', 'error')
    
    doctor = Doctor()
    doctors = doctor.get_all()
    return render_template('book_appointment.html', doctors=doctors)

@patient_bp.route('/medical-history')
@login_required
def medical_history():
    diagnosis = Diagnosis()
    records = diagnosis.get_by_patient(session['user_id'])
    return render_template('medical_history.html', records=records)
