from sqlalchemy import Column, Integer, String, ForeignKey, DECIMAL
from sqlalchemy.orm import relationship

from app.core.database import Base


class Doctor(Base):
    __tablename__ = "doctors"

    doctor_id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.user_id"),
        nullable=False
    )

    specialization = Column(String(100))

    qualification = Column(String(200))

    experience_years = Column(Integer)

    consultation_fee = Column(DECIMAL(10, 2))

    status = Column(String(20), default="active")

    user = relationship("User")