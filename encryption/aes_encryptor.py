# encryption/aes_encryptor.py
# AES symmetric encryption helper using PyCryptodome (EAX mode).
# EAX provides both confidentiality and authentication (via tag).
import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from typing import Tuple

class AESCipher:
    """
    AES-256 encryption/decryption helper.
    - Expects a 32-byte key (AES-256).
    - We use EAX mode: it gives us a nonce and a MAC tag to verify integrity.
    """
    def __init__(self,key:bytes):
        # The key must be bytes. For AES-256 we expect 32 bytes.
        # Keep this key secret! Do NOT commit it to git.
        self.key=key
    
    def encrypt(self, plaintext: str) -> str:
        """
        Encrypt a UTF-8 string.
        Returns a base64-encoded string that contains: nonce + tag + ciphertext.
        We encode because ciphertext is binary and needs safe transport/storage.
        """
         # Create a new AES cipher in EAX mode. A random nonce is generated.
        cipher = AES.new(self.key, AES.MODE_EAX)

        # Encrypt the plaintext (we must pass bytes)
        ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode('utf-8'))
        
        # Concatenate nonce + tag + ciphertext in that order for decryption later.
        combinded = cipher.nonce + tag + ciphertext

        # Return base64 so we can send/store it as text.
        return base64.b64encode(combinded).decode('utf-8')
    
    def decrypt(self, encrypted_text: str) -> str:
        """
        Decrypt the base64-encoded string produced by `encrypt`.
        This will verify the tag and raise an exception if verification fails.
        """
        # Decode base64 to raw bytes
        raw = base64.b64decode(encrypted_text)

        # EAX nonce length is typically 16 bytes for AES; tag is 16 bytes as well.
        # We split accordingly: first 16 bytes nonce, next 16 bytes tag, rest is ciphertext.

        nonce = raw[:16]
        tag = raw[16:32]
        ciphertext = raw[32:]

        # Create cipher with same nonce for decryption
        cipher = AES.new(self.key, AES.MODE_EAX, nonce=nonce)

        # Decrypt and verify tag. If tag doesn't match, this raises a ValueError.
        plaintext_bytes = cipher.decrypt_and_verify(ciphertext, tag)

        # Return decoded string
        return plaintext_bytes.decode('utf-8')
    # Helper: generate a secure AES key (32 bytes). Use this in key management code.
    def generate_aes_key() -> bytes:
        """
        Generate a secure random 32-byte key suitable for AES-256.
        Use secure storage for this key (file with restricted perms or a key vault).
        """
        return get_random_bytes(32)


        

        





 