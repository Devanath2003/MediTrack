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
                years_experience=14,
            ),
        )

        doc2 = Doctor(
            full_name="dr. Kiran Thomas",
            speciality="General Medicine",
            consultation_fee=Decimal("400.00"),

        )

        patient1 = Patient(
            full_name="Anjali Menon",
            age=29,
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
            appointment_time=datetime(2026,12,5,10,30),
            status="COMPLETED",
            notes="Routine ECG and blood pressure check",
            prescription_items=[
                PrescriptionItem(medication=med1, dosage="0-0-1 after dinner", duration_days=30),
                PrescriptionItem(medication=med2, dosage="0-1-0 after lunch", duration_days=30),
            ],
        )

        # Adding appt1 and doc 2 cascades and saves all linked objects in one transaction

        session.add_all([appt1, doc2]) #athayath - appt1 maps to doc 1 ,and all other tables, while doc 2 is independent , so ath 2 um mathram math
        session.commit()
        print("Step 2: Sample records inserted via ORM")

    # Query and verify relationships

    doctors = session.scalars(select(Doctor).options(joinedload(Doctor.profile))).all()
    print("\n____DOCTORS & PROFILES (1:1)____")
    for doc in doctors:
        room = doc.profile.room_number if doc.profile else "Unasssigned"
        print(f"{doc.full_name} ({doc.speciality}) -> Room: {room}")

    stmt = (
        select(Appointment).options(
            joinedload(Appointment.patient),
            joinedload(Appointment.doctor),
            joinedload(Appointment.prescription_items).joinedload(PrescriptionItem.medication),

        ).order_by(Appointment.appointment_time.asc())
    )

    appointments = session.scalars(stmt).unique().all()

    print("\n____APPOINTMENTS & PRESCRIPTIONS (1:N & M:N)____")
    for appt in appointments:
        print(f"#{appt.id} | {appt.patient.full_name} with {appt.doctor.full_name} [{appt.status}]")

        for item in appt.prescription_items:
            print(f"    -> Rx: {item.medication.name} {item.dosage}, {item.duration_days}")


        
    

