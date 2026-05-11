import base64
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5


def _load_private_key(key_path):
    """Load RSA private key from PEM file."""
    with open(key_path, 'r') as f:
        return RSA.import_key(f.read())


def decrypt_data(encrypted_data, key_path):
    """Decrypt data using RSA private key (PKCS1 v1.5 padding).

    Matches the Java RSAUtils.getDecryptData() implementation:
    - Base64 decode the encrypted input
    - RSA/ECB/PKCS1Padding decryption
    - Return UTF-8 decoded string
    """
    private_key = _load_private_key(key_path)
    cipher = PKCS1_v1_5.new(private_key)

    encrypted_bytes = base64.b64decode(encrypted_data)
    decrypted_bytes = cipher.decrypt(encrypted_bytes, None)

    return decrypted_bytes.decode('utf-8')
