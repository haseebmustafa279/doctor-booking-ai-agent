from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import Time
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.sql import func

from sqlalchemy.orm import relationship

from app.core.database import Base


class Appointment(Base):

    __tablename__ = "appointments"

    appointment_id = Column(Integer, primary_key=True)

    patient_id = Column(
        Integer,
        ForeignKey("users.user_id")
    )

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.doctor_id")
    )

    schedule_id = Column(
        Integer,
        ForeignKey("doctor_schedules.schedule_id")
    )

    appointment_date = Column(Date)

    appointment_time = Column(Time)

    reason = Column(String(255))

    status = Column(String(30), default="Pending")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    patient = relationship("User")

    doctor = relationship("Doctor")

    schedule = relationship("DoctorSchedule")