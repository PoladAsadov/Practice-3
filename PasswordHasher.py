from argon2 import PasswordHasher

ph = PasswordHasher()                         # create a hasher with default parameters
hashed_password = ph.hash("supersecret")      # hash a plaintext password
print("Hash:", hashed_password)

# Later, to verify the password:
if ph.verify(hashed_password, "supersecret"):
    print("Verification successful!")
