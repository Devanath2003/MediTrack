from datetime import datetime
from decimal import Decimal

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, Numeric , String, Text, Integer, func
from sqlalchemy.orm import Mapped, mapped_column, relationship


from app.database import Base

class Patient(Base):

    __tablename__ = "patients"


    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)
    blood_group: Mapped[str | None] = mapped_column(String(5))
    city: Mapped[str] = mapped_column(String(50), default="Kochi")
    is_acitve: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # 1: N -> One patient has many appointments

    appointments: Mapped[list["Appointment"]] = relationship(back_populates="patient")


class Doctor(Base):

    __tablename__ = "doctors"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False)
    speciality: Mapped[str] = mapped_column(String(60), nullable=False)
    consultation_fee: Mapped[Decimal] = mapped_column(Numeric(8,2), nullable=False,)

    __table_args__ = (CheckConstraint("consultation_fee >= 0", name="check_fee_non_negative"),)

    # 1:1 Every doctor may have one doctor profile

    profile: Mapped["DoctorProfile | None"] = relationship(back_populates="doctor", uselist=False, cascade="all, delete-orphan")

    # uselist - tells SQLAlchemy this returns a single object, not a list
    #cascade - all: says be save or delete happen to the profile as happens to the doctor, orphan_delete: delte profiles that don't have corresponding doctor mapped

    # 1: N -> One doctor can have many appointments

    appointments: Mapped[list["Appointment"]] = relationship(back_populates="doctor")




class DoctorProfile(Base):

    __tablename__ = "doctor_profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    doctor_id: Mapped[int] = mapped_column(ForeignKey("doctors.id", ondelete="CASCADE"), unique=True, nullable=False)
    license_number: Mapped[str] = mapped_column(String(30), unique=True, nullable=False)
    room_number: Mapped[str] = mapped_column(String(10), nullable=False)
    years_experience: Mapped[int] = mapped_column(Integer,default=0)

    doctor: Mapped["Doctor"] = relationship(back_populates="profile")

class Appointment(Base):

    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(primary_key=True)
    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id", ondelete="RESTRICT"),index=True, nullable=False)
    doctor_id: Mapped[int] = mapped_column(ForeignKey("doctors.id", ondelete="RESTRICT"), index=True, nullable=False)
    appointment_time: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="SCHEDULED")
    notes: Mapped[str] = mapped_column(Text)

    __table_args__ = (CheckConstraint("status IN ('SCHEDULED','COMPLETED','CANCELLED')", name="check_status_valid"),)

    patient: Mapped["Patient"] = relationship(back_populates="appointments")
    doctor: Mapped["Doctor"] = relationship(back_populates="appointments")

    # M:N -> association link to prescribed medicines
    prescription_items: Mapped[list["PrescriptionItem"]] = relationship(back_populates="appointment", cascade="all, delete-orphan")


class Medication(Base):

    __tablename__ = "medications"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    unit_price: Mapped[Decimal] = mapped_column(Numeric(8,2), nullable=False)

    prescription_items: Mapped[list["PrescriptionItem"]] = relationship(back_populates="medication")

class PrescriptionItem(Base):

    __tablename__ = "prescription_items"

    appointment_id: Mapped[int] = mapped_column(ForeignKey("appointments.id", ondelete="CASCADE"), primary_key=True)
    medication_id: Mapped[int] = mapped_column(ForeignKey("medications.id",ondelete="RESTRICT"), primary_key=True)

    dosage: Mapped[str] = mapped_column(String(50), nullable=False)
    duration_days: Mapped[int] = mapped_column(nullable=False)

    appointment: Mapped["Appointment"] = relationship(back_populates="prescription_items")
    medication: Mapped["Medication"] = relationship(back_populates="prescription_items")


print("Completed.")
