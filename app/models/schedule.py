from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy import String
from sqlalchemy import Time

from sqlalchemy.orm import relationship

from app.core.database import Base


class DoctorSchedule(Base):

    __tablename__ = "doctor_schedules"

    schedule_id = Column(Integer, primary_key=True)

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.doctor_id")
    )

    day_of_week = Column(String(20))

    start_time = Column(Time)

    end_time = Column(Time)

    doctor = relationship("Doctor")