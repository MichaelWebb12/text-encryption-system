# main.py
# Simple CLI demonstration of the encryption modules.
# EDITED: Now accepts user input for the message.

from encryption.aes_encryptor import AESCipher
from encryption.rsa_encryptor import RSAEncryptor
from encryption.hashing import hash_text
from utils.key_manager import load_or_generate_aes_key, load_or_generate_rsa_keys
from utils.logger import get_logger

logger = get_logger()

# Global variable to store user input
user_plaintext = ""

def get_user_input():
    """Prompts the user to enter the message to be encrypted/hashed."""
    global user_plaintext
    print("\n-------------------------------------------------")
    print("Welcome to the Cryptography Demo!")
    
    # Use input() to capture the user's message
    message = input("👉 Enter the message you want to encrypt and hash: \n> ")
    
    if not message:
        message = "Default message if user enters nothing."
        logger.warning(f"No message entered. Using default: '{message}'")
    
    user_plaintext = message
    print("-------------------------------------------------")


def demo_aes():
    # Load (or create) AES key
    aes_key = load_or_generate_aes_key()  # bytes, 32 bytes for AES-256
    aes = AESCipher(aes_key)

    plaintext = user_plaintext
    logger.info(f"AES demo: Encrypting: '{plaintext}'")
    
    # Encryption
    encrypted = aes.encrypt(plaintext)
    logger.info(f"AES Encrypted (base64): {encrypted}")

    # Decryption to verify
    decrypted = aes.decrypt(encrypted)
    logger.info(f"AES Decrypted: {decrypted}")

def demo_rsa():
    # Load or generate RSA keys (persisted to files)
    pub_pem, priv_pem = load_or_generate_rsa_keys()
    # Initialize RSAEncryptor with private key so we can decrypt too
    rsa = RSAEncryptor(private_key_pem=priv_pem)

    plaintext = user_plaintext
    logger.info(f"RSA demo: Encrypting: '{plaintext}'")
    
    # Encryption
    enc = rsa.encrypt(plaintext)
    logger.info(f"RSA Encrypted (base64): {enc}")

    # Decryption
    dec = rsa.decrypt(enc)
    logger.info(f"RSA Decrypted: {dec}")

def demo_hash():
    text = user_plaintext
    digest = hash_text(text)
    logger.info(f"SHA-256('{text}') = {digest}")

def main():
    logger.info("Starting Text Encryption System demos")
    
    # Step 1: Get input from the user
    get_user_input()
    
    # Step 2: Run demos with the user's message
    demo_aes()
    demo_rsa()
    demo_hash()
    
    logger.info("Demos complete")

if __name__ == "__main__":
    main()