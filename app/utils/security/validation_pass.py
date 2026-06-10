from app.utils.security.password import (
    hash_password,
    verify_password
)

senha = "samuel123"

hash_generated = hash_password(senha)

print(f"Hash: {hash_generated}")

print(
    verify_password(
        "samuel123",
        hash_generated
    )
)

print(
    verify_password(
        "samuel456",
        hash_generated
    )
)

# Run : python -m app.utils.security.validation_pass