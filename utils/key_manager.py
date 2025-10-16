# utils/key_manager.py
# Simple key management utilities: generate/load AES key and RSA keys from files.

import os
from typing import Tuple, Optional
from Crypto.Random import get_random_bytes
from Crypto.PublicKey import RSA

AES_KEY_FILENAME = "aes.key"
RSA_PUBLIC_FILENAME = "rsa_public.pem"
RSA_PRIVATE_FILENAME = "rsa_private.pem"

def load_or_generate_aes_key(filename: str = AES_KEY_FILENAME) -> bytes:
    """
    Load AES key from `filename` if it exists; otherwise generate and save one.
    The AES key is raw binary bytes (not base64-encoded here).
    """
    if os.path.exists(filename):
        # Read key bytes
        with open(filename, "rb") as f:
            return f.read()
    else:
        # Generate a new 32-byte key for AES-256
        key = get_random_bytes(32)
        # Write to file - restrict permissions manually in production
        with open(filename, "wb") as f:
            f.write(key)
        return key

def load_or_generate_rsa_keys(pub_path: str = RSA_PUBLIC_FILENAME,
                              priv_path: str = RSA_PRIVATE_FILENAME) -> Tuple[bytes, bytes]:
    """
    Load RSA keys if they exist; otherwise generate and save a new pair.
    Returns (public_pem, private_pem).
    """
    if os.path.exists(pub_path) and os.path.exists(priv_path):
        with open(pub_path, "rb") as f:
            pub = f.read()
        with open(priv_path, "rb") as f:
            priv = f.read()
        return pub, priv
    else:
        # Generate new RSA key pair
        key = RSA.generate(2048)
        public_pem = key.publickey().export_key()
        private_pem = key.export_key()
        with open(pub_path, "wb") as f:
            f.write(public_pem)
        with open(priv_path, "wb") as f:
            f.write(private_pem)
        # Note: in production, protect the private key file (NTFS permissions or a vault)
        return public_pem, private_pem
