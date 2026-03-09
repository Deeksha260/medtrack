from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.patient import Patient
from models.doctor import Doctor

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register/patient', methods=['GET', 'POST'])
def register_patient():
    if request.method == 'POST':
        patient = Patient()
        try:
            patient_id = patient.create(
                email=request.form['email'],
                password=request.form['password'],
                name=request.form['name'],
                phone=request.form['phone'],
                dob=request.form['dob']
            )
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('auth.login_patient'))
        except Exception as e:
            flash(f'Registration failed: {str(e)}', 'error')
    return render_template('register_patient.html')

@auth_bp.route('/login/patient', methods=['GET', 'POST'])
def login_patient():
    if request.method == 'POST':
        patient = Patient()
        user = patient.get_by_email(request.form['email'])
        if user and patient.verify_password(user['Password'], request.form['password']):
            session['user_id'] = user['PatientID']
            session['user_type'] = 'patient'
            session['user_name'] = user['Name']
            return redirect(url_for('patient.dashboard'))
        flash('Invalid credentials', 'error')
    return render_template('login_patient.html')

@auth_bp.route('/login/doctor', methods=['GET', 'POST'])
def login_doctor():
    if request.method == 'POST':
        doctor = Doctor()
        user = doctor.get_by_email(request.form['email'])
        if user and doctor.verify_password(user['Password'], request.form['password']):
            session['user_id'] = user['DoctorID']
            session['user_type'] = 'doctor'
            session['user_name'] = user['Name']
            return redirect(url_for('doctor.dashboard'))
        flash('Invalid credentials', 'error')
    return render_template('login_doctor.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('main.index'))
