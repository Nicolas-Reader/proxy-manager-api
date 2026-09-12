from authx import AuthX, AuthXConfig
from fastapi import Depends, Request

from pwdlib import PasswordHash

from src.config import settings


config = AuthXConfig()
config.JWT_SECRET_KEY = settings.AUTH_KEY
config.JWT_ACCESS_COOKIE_NAME = "auth_token"
config.JWT_TOKEN_LOCATION = ["cookies"]
config.JWT_COOKIE_CSRF_PROTECT = False

security = AuthX(config=config)
pwd_hash = PasswordHash.recommended()

SecurityRequiredDep = Depends(security.access_token_required)

def create_access_token(user_id: int) -> tuple[str, str]:
    return config.JWT_ACCESS_COOKIE_NAME, security.create_access_token(uid=str(user_id))

async def get_user_id_from_token(request: Request) -> int:
    token = await security.get_token_from_request(request)
    payload = security.verify_token(token, verify_csrf=False)
    return int(payload.sub)

def hash_password(password: str) -> str:
    return pwd_hash.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_hash.verify(password, hashed)