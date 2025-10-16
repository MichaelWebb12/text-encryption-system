# encryption/rsa_encryptor.py
# RSA asymmetric key operations using PyCryptodome.
# Use RSA for small messages or for secure exchange of symmetric keys.

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64
from typing import Optional, Tuple

class RSAEncryptor:
    """
    RSAEncryptor can:
    - generate a new keypair if none provided
    - load from existing PEM bytes (private or public)
    - encrypt using the public key and decrypt using the private key
    """

    def __init__(self, private_key_pem: Optional[bytes] = None, public_key_pem: Optional[bytes] = None):
        if private_key_pem:
            # If we have private key bytes, import them and derive public key from it
            self._private_key = RSA.import_key(private_key_pem)
            self._public_key = self._private_key.publickey()
        elif public_key_pem:
            # Only public key available (we cannot decrypt in this case)
            self._public_key = RSA.import_key(public_key_pem)
            self._private_key = None
        else:
            # No keys provided: generate a new 2048-bit RSA keypair
            self._private_key = RSA.generate(2048)
            self._public_key = self._private_key.publickey()

        # PKCS1_OAEP is a secure padding scheme for RSA encryption
        self._encryptor = PKCS1_OAEP.new(self._public_key)
        # Decryptor exists only if private key is present
        self._decryptor = PKCS1_OAEP.new(self._private_key) if self._private_key else None

    def encrypt(self, message: str) -> str:
        """
        Encrypt a UTF-8 string with the public key.
        Returns base64-encoded ciphertext.
        """
        encrypted = self._encryptor.encrypt(message.encode('utf-8'))
        return base64.b64encode(encrypted).decode('utf-8')

    def decrypt(self, encrypted_message: str) -> str:
        """
        Decrypt a base64-encoded message using the private key.
        Raises an error if private key not available or decryption fails.
        """
        if not self._decryptor:
            raise ValueError("Private key not loaded; cannot decrypt.")
        enc_bytes = base64.b64decode(encrypted_message)
        decrypted = self._decryptor.decrypt(enc_bytes)
        return decrypted.decode('utf-8')

    def export_keys(self) -> Tuple[bytes, Optional[bytes]]:
        """
        Return (public_pem, private_pem or None).
        Useful to save to files or to share the public key.
        """
        public_pem = self._public_key.export_key()
        private_pem = self._private_key.export_key() if self._private_key else None
        return public_pem, private_pem

    def save_keys_to_files(self, public_path: str, private_path: Optional[str] = None):
        """
        Save public key to `public_path`, and private key to `private_path` (if provided).
        Be sure to restrict file permissions on the private key file.
        """
        pub, priv = self.export_keys()
        with open(public_path, "wb") as f:
            f.write(pub)
        if priv and private_path:
            with open(private_path, "wb") as f:
                f.write(priv)
