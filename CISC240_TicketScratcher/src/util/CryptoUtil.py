"""
Reused from another project of mine.
"""

# Imports
from cryptography.hazmat.primitives import hashes

def hash_text(text_input: str) -> str:
    """
    Crease a Digest using SHA256 Hash, and uses that digest to hash the user's vault password for security.

    :param text_input: Text to hash
    :type text_input: str
    :return: The hash of the input
    :rtype: str
    """
    digest = hashes.Hash(hashes.SHA256())
    digest.update(text_input.encode("utf-8"))
    return digest.finalize().hex()