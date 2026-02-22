import base64
import binascii
import os

from cryptography.fernet import Fernet

_KEYGEN_HINT = 'python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"'


def _validate_fernet_key(key: str, env_name: str) -> bytes:
    if not key:
        raise RuntimeError(
            f"{env_name} environment variable is not set. "
            f"Generate one with: {_KEYGEN_HINT}"
        )
    try:
        key_bytes = key.encode() if isinstance(key, str) else key
        decoded = base64.urlsafe_b64decode(key_bytes)
        if len(decoded) != 32:
            raise ValueError(f"Decoded key is {len(decoded)} bytes, expected 32")
        Fernet(key_bytes)
        return key_bytes
    except (ValueError, binascii.Error) as exc:
        raise RuntimeError(
            f"{env_name} is not a valid Fernet key: {exc}. "
            f"Generate one with: {_KEYGEN_HINT}"
        ) from exc


FERNET_KEY = os.environ.get("FERNET_KEY", "")
JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "")

_fernet_key = _validate_fernet_key(FERNET_KEY, "FERNET_KEY")

if not JWT_SECRET_KEY:
    raise RuntimeError(
        "JWT_SECRET_KEY environment variable is not set. "
        f"Generate one with: {_KEYGEN_HINT}"
    )


def _get_fernet() -> Fernet:
    return Fernet(_fernet_key)


def encrypt_token(plain: str) -> str:
    return _get_fernet().encrypt(plain.encode()).decode()


def decrypt_token(cipher: str) -> str:
    return _get_fernet().decrypt(cipher.encode()).decode()
