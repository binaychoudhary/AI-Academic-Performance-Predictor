import hashlib

def hash_password(password):
    """
    Convert a plain text password into a SHA-256 hash.
    """

    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed_password):
    """
    Verify whether the entered password matches the stored hash.
    """

    return hash_password(password) == hashed_password

#if __name__ == "__main__":
    password = "teacher123"

    hashed = hash_password(password)

    print("Original:", password)
    print("Hash:", hashed)
    print("Verified:", verify_password("teacher123", hashed))

