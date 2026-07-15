from app.core.database import engine
from app.core.database import DATABASE_URL

print(DATABASE_URL)
try:
    with engine.connect() as connection:
        print("✅ Database Connected Successfully!")
except Exception as e:
    print("❌ Database Connection Failed")
    print(e)