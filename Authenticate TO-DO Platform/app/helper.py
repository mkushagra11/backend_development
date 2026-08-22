from pwdlib import PasswordHash
from pwdlib.exceptions import UnknownHashError
import jwt
from datetime import datetime, timedelta, timezone

from app.config.app_config import getAppConfig


def hashed_password(password):
    passwordHash = PasswordHash.recommended()
    return passwordHash.hash(password)

def verifyPassword(plain_password, password_hash):
    passwordHash = PasswordHash.recommended()
    try:
        return passwordHash.verify(plain_password, password_hash)
    except UnknownHashError:
        return False

def createAccessToken(data: dict, expires_in_minutes=30):
    config = getAppConfig()
    to_encode = data.copy()
    expires_in = datetime.now(timezone.utc) + timedelta(minutes=expires_in_minutes)
    to_encode.update({"exp": expires_in})
    encoded_jwt = jwt.encode(to_encode, config.secret_key, algorithm=config.algorithm or "HS256")
    return encoded_jwt

def decodeAccessToken(access_token: str):
    config = getAppConfig()
    return jwt.decode(access_token, config.secret_key, algorithm=config.algorithm or "HS256")
