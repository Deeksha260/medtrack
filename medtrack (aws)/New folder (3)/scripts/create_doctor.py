#!/usr/bin/env python3
"""Script to create a doctor account for testing"""

from models.doctor import Doctor

def create_doctor():
    doctor = Doctor()
    
    print("Create Doctor Account")
    print("-" * 40)
    
    email = input("Email: ")
    password = input("Password: ")
    name = input("Full Name: ")
    specialization = input("Specialization: ")
    license_number = input("License Number: ")
    
    try:
        doctor_id = doctor.create(
            email=email,
            password=password,
            name=name,
            specialization=specialization,
            license_number=license_number
        )
        print(f"\nDoctor account created successfully!")
        print(f"Doctor ID: {doctor_id}")
    except Exception as e:
        print(f"\nError: {str(e)}")

if __name__ == '__main__':
    create_doctor()
