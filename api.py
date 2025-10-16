# api.py
# FastAPI application exposing endpoints for AES and RSA operations + hashing.
# This is for demonstration and local integration testing.

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from utils.key_manager import load_or_generate_aes_key, load_or_generate_rsa_keys
from encryption.aes_encryptor import AESCipher
from encryption.rsa_encryptor import RSAEncryptor
from encryption.hashing import hash_text, verify_integrity
from utils.logger import get_logger

app = FastAPI(title="Text Encryption System API")
logger = get_logger()

# Load/generate keys on startup (persisted to files by key_manager)
aes_key = load_or_generate_aes_key()
public_pem, private_pem = load_or_generate_rsa_keys()

# Initialize helper objects. RSAEncryptor receives private_pem so it can decrypt.
aes_cipher = AESCipher(aes_key)
rsa_encryptor = RSAEncryptor(private_key_pem=private_pem)

# Request models (input validation)
class TextRequest(BaseModel):
    text: str

class EncryptedRequest(BaseModel):
    data: str  # base64-encoded encrypted data

class IntegrityRequest(BaseModel):
    text: str
    hash_value: str

@app.get("/")
def root():
    # Simple root endpoint to verify the API is up
    return {"message": "Text Encryption System API — up and running"}

@app.post("/aes/encrypt")
def aes_encrypt(req: TextRequest):
    # Encrypt with AES and return base64 string
    try:
        encrypted = aes_cipher.encrypt(req.text)
        logger.info("AES encryption performed")
        return {"encrypted_text": encrypted}
    except Exception as e:
        logger.exception("AES encryption failed")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/aes/decrypt")
def aes_decrypt(req: EncryptedRequest):
    # Decrypt AES-encrypted base64 data
    try:
        decrypted = aes_cipher.decrypt(req.data)
        logger.info("AES decryption performed")
        return {"decrypted_text": decrypted}
    except Exception as e:
        logger.exception("AES decryption failed")
        raise HTTPException(status_code=400, detail="Decryption failed")

@app.post("/rsa/encrypt")
def rsa_encrypt(req: TextRequest):
    # Encrypt with RSA public key
    try:
        encrypted = rsa_encryptor.encrypt(req.text)
        logger.info("RSA encryption performed")
        return {"encrypted_text": encrypted}
    except Exception as e:
        logger.exception("RSA encryption failed")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/rsa/decrypt")
def rsa_decrypt(req: EncryptedRequest):
    # Decrypt RSA-encrypted base64 data (private key used on server)
    try:
        decrypted = rsa_encryptor.decrypt(req.data)
        logger.info("RSA decryption performed")
        return {"decrypted_text": decrypted}
    except Exception as e:
        logger.exception("RSA decryption failed")
        raise HTTPException(status_code=400, detail="Decryption failed")

@app.post("/hash")
def hash_message(req: TextRequest):
    # Return SHA-256 digest
    digest = hash_text(req.text)
    logger.info("Hash created")
    return {"hash": digest}

@app.post("/verify")
def verify_message(req: IntegrityRequest):
    # Verify if provided hash matches the text hash
    verified = verify_integrity(req.text, req.hash_value)
    logger.info(f"Integrity verification: {verified}")
    return {"verified": verified}

    
 
 