from datetime import datetime
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import joinedload

from app.database import Base, SessionLocal, engine
from app.models import(
    Appointment,
    Doctor,
    DoctorProfile,
    Medication,
    Patient,
    PrescriptionItem,
)

# 1. Create all 6 tables in postgresql from our orm models

Base.metadata.create_all(bind=engine)
print("Step 1: ALl tables created in PSQL")

with SessionLocal() as session:

    # Insert data using python objects (only if doctors table is empty)

    existing_doctor = session.scalar(select(Doctor).limit(1))
    if not existing_doctor:
        # We ony attach DoctorProfile directly to Doctor, SQLAlchemy fills doctor_id automatically

        doc1 = Doctor(
            full_name="Dr. Arun Varma",
            speciality="Cardiology",
            consultation_fee=Decimal("800.00"),
            profile=DoctorProfile(
                license_number="KMC-44910",
                room_number="Room 201",
                years_expereience=14,
            ),
        )

        doc2 = Doctor(
            full_name="dr. Kiran Thomas",
            speciality="General Medicine",
            consultation_fee=Decimal("400.00"),

        )

        patient1 = Patient(
            full_name="Anjali Menon",
            age=29
            blood_group="O+",
            city="Kochi",

        )

        med1 = Medication(
            name="Atorvastatin 10mg",
            unit_price=Decimal("120.00"),
            
            )
        med2 = Medication(
            name="Aspirin 75mg",
            unit_price=Decimal("45.00"),
        )

        # Link appointment directly to patient1 and doct object, plus M:N prescriptions

        appt1 = Appointment(
            patient=patient1,
            doctor=doc1,
            appointment_time=datetime(2026,12,5,10,30)
            status="COMPLETED",
            notes="Routine ECG and blood pressure check",
            prescription_items=[
                PrescriptionItem(medication=med1, dosage="0-0-1 after dinner", duration_days=30),
                PrescriptionItem(Medication=med2, dosage="0-1-0 after lunch", duration_days=30),
            ],
        )