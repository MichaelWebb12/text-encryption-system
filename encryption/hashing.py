# encryption/hashing.py
# Utilities for hashing and HMAC-based message authentication.

import hashlib
import hmac
from typing import Union

def hash_text(text: str) -> str:
    """
    Compute a SHA-256 hex digest of the text.
    This is a one-way hash useful for checksums or simple integrity checks.
    """
    return hashlib.sha256(text.encode('utf-8')).hexdigest()

def verify_integrity(text: str, expected_hash: str) -> bool:
    """
    Compare computed hash with expected hash.
    Returns True if they match, False otherwise.
    """
    return hashlib.sha256(text.encode('utf-8')).hexdigest() == expected_hash

def hmac_signature(key: Union[bytes, str], message: str) -> str:
    """
    Compute an HMAC-SHA256 signature.
    HMAC requires a secret key (shared by both parties).
    Use HMAC when you need to ensure authenticity and integrity with a secret key.
    """
    if isinstance(key, str):
        key = key.encode('utf-8')
    signature = hmac.new(key, message.encode('utf-8'), hashlib.sha256).hexdigest()
    return signature
