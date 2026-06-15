import os
from datetime import datetime, timedelta, timezone
import jwt
import bcrypt
from fastapi import HTTPException, status
from dotenv import load_dotenv

from models.user_model import User
from schemas.auth_schema import SignUpSchema, SignInSchema

# Загружаем переменные окружения
load_dotenv()

# Тянем секрет из .env, убирая хардкод
JWT_SECRET = os.getenv("JWT_SECRET", "super_secret_key_roomify")

async def sign_up_user(data: SignUpSchema):
    try:
        candidate = await User.find_one(User.email == data.email)
        if candidate:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"message": "User with this email already exists"}
            )

        salt = bcrypt.gensalt()
        hashed_password = bcrypt.hashpw(data.password.encode('utf-8'), salt).decode('utf-8')
        
        new_user = User(
            username=data.username,
            email=data.email,
            password=hashed_password
        )
        await new_user.insert()

        payload = {
            "userId": str(new_user.id),
            "email": new_user.email,
            "exp": datetime.now(timezone.utc) + timedelta(hours=24)
        }
        token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")

        return {
            "message": "User created successfully",
            "token": token,
            "user": {
                "id": str(new_user.id),
                "username": new_user.username,
                "email": new_user.email
            }
        }
    except HTTPException as he:
        raise he
    except Exception as error:
        print("CRITICAL BACKEND ERROR IN SIGNUP:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "Internal server error", "error": str(error)}
        )

async def sign_in_user(data: SignInSchema):
    try:
        user = await User.find_one(User.email == data.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"message": "Invalid email or password"}
            )

        is_match = bcrypt.checkpw(data.password.encode('utf-8'), user.password.encode('utf-8'))
        if not is_match:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={"message": "Invalid email or password"}
            )

        payload = {
            "userId": str(user.id),
            "email": user.email,
            "exp": datetime.now(timezone.utc) + timedelta(hours=24)
        }
        token = jwt.encode(payload, JWT_SECRET, algorithm="HS256")

        return {
            "message": "Success authorization",
            "token": token,
            "user": {"id": str(user.id), "username": user.username, "email": user.email},
        }
    except HTTPException as he:
        raise he
    except Exception as error:
        print("CRITICAL BACKEND ERROR IN SIGNIN:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "Internal server error", "error": str(error)}
        )