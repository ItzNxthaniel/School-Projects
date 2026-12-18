# Nathaniel C. Moratto
# May 7th, 2025
# Final Project - CryptoHandler Class

# Imports
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

"""
    Derive a key for encryption/decryption from a password.
    
    Uses PBKDF2HMAC with SHA256 and 100,000 iterations.
    For simplicity and my own sanity, an empty salt is used.
    Returns a base64-encoded key.
"""
def derive_key_from_password(password):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=b"",
        iterations=100000,
        backend=default_backend()
    )
    return base64.urlsafe_b64encode(kdf.derive(password.encode()))

"""
    Class for handling cryptographic operations.
    
    Helper functions wrapped into a class for ease of use, and cleanup the main file.    
"""
class CryptoHandler:
    def __init__(self):
        self.fernet = None

    # Crease a Digest using SHA256 Hash, and uses that digest to hash the user's vault password for security.
    def hash_password(self, password):
        digest = hashes.Hash(hashes.SHA256())
        digest.update(password.encode())
        return digest.finalize()

    # Setup Fernet using a key derived from the password.
    def setup_fernet(self, password):
        key = derive_key_from_password(password)
        self.fernet = Fernet(key)

    # Encrypt the user's password using fernet.
    def encrypt_password(self, password):
        return self.fernet.encrypt(password.encode())

    # Decrypt the user's password using fernet.
    def decrypt_password(self, password):
        return self.fernet.decrypt(password).decode()