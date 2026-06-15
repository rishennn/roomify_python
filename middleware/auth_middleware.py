import os
from typing import Optional
import jwt
from fastapi import Header, HTTPException, status
from pydantic import BaseModel

JWT_SECRET = os.getenv("JWT_SECRET", "super_secret_key_roomify")

class TokenPayload(BaseModel):
    userId: str
    email: str

async def get_current_user(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Auth error: Token missing"
        )
    
    try:
        token_type, token = authorization.split(" ")
        if token_type.lower() != "bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, 
                detail="Invalid token type"
            )
            
        decoded = jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        return TokenPayload(userId=decoded["userId"], email=decoded["email"])
    except (ValueError, jwt.PyJWTError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Invalid token"
        )