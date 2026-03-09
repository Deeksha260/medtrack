from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.appointment import Appointment
from models.diagnosis import Diagnosis
from services.sns_service import SNSService

doctor_bp = Blueprint('doctor', __name__, url_prefix='/doctor')

def login_required(f):
    def wrapper(*args, **kwargs):
        if 'user_id' not in session or session.get('user_type') != 'doctor':
            return redirect(url_for('auth.login_doctor'))
        return f(*args, **kwargs)
    wrapper.__name__ = f.__name__
    return wrapper

@doctor_bp.route('/dashboard')
@login_required
def dashboard():
    appointment = Appointment()
    appointments = appointment.get_by_doctor(session['user_id'])
    return render_template('doctor_dashboard.html', appointments=appointments)

@doctor_bp.route('/submit-diagnosis/<appointment_id>', methods=['GET', 'POST'])
@login_required
def submit_diagnosis(appointment_id):
    if request.method == 'POST':
        diagnosis = Diagnosis()
        appointment = Appointment()
        try:
            appt = appointment.get_by_id(appointment_id)
            diagnosis_id = diagnosis.create(
                patient_id=appt['PatientID'],
                doctor_id=session['user_id'],
                appointment_id=appointment_id,
                diagnosis_text=request.form['diagnosis'],
                prescription=request.form['prescription']
            )
            
            sns = SNSService()
            sns.send_diagnosis_notification('', session['user_name'])
            
            flash('Diagnosis submitted successfully!', 'success')
            return redirect(url_for('doctor.dashboard'))
        except Exception as e:
            flash(f'Submission failed: {str(e)}', 'error')
    
    appointment = Appointment()
    appt = appointment.get_by_id(appointment_id)
    return render_template('submit_diagnosis.html', appointment=appt)
