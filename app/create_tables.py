from app.core.database import Base, engine

# Import all models so SQLAlchemy knows about them
from app.models.user import User
from app.models.doctor import Doctor
from app.models.schedule import DoctorSchedule
from app.models.appointment import Appointment

print("Creating database tables...")

Base.metadata.create_all(bind=engine)

print("✅ All tables created successfully!")