#!/usr/bin/env python3
"""Add sample data for testing"""

from models.doctor import Doctor

def add_sample_doctor():
    doctor = Doctor()
    
    # Add a sample doctor
    try:
        doctor_id = doctor.create(
            email='doctor@medtrack.com',
            password='doctor123',
            name='Dr. John Smith',
            specialization='General Medicine',
            license_number='MD12345'
        )
        print(f"✅ Sample doctor created successfully!")
        print(f"   Email: doctor@medtrack.com")
        print(f"   Password: doctor123")
        print(f"   Doctor ID: {doctor_id}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == '__main__':
    print("Adding sample data to MedTrack...")
    print("-" * 50)
    add_sample_doctor()
    print("-" * 50)
    print("\n✨ You can now:")
    print("   1. Register as a patient at http://localhost:5000")
    print("   2. Login as doctor with: doctor@medtrack.com / doctor123")
