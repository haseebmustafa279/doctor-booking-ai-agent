from app.core.security import hash_password, verify_password

password = "12345678"

hashed = hash_password(password)

print("Hash:", hashed)

print(
    "Verify:",
    verify_password(
        "12345678",
        hashed
    )
)