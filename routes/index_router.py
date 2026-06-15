import json
import anyio
from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.responses import JSONResponse
from middleware.auth_middleware import get_current_user, TokenPayload

from controllers.index_controller import sign_up_user, sign_in_user
from controllers.layout_controller import (
    save_new_layout, 
    get_user_layouts, 
    delete_user_layout, 
    update_user_layout 
)
from schemas.auth_schema import SignUpSchema, SignInSchema
from schemas.layout_schema import SaveLayoutSchema

router = APIRouter()

@router.post('/auth/signup', status_code=status.HTTP_201_CREATED)
async def sign_up(body: SignUpSchema):
    return await sign_up_user(body)

@router.post('/auth/signin', status_code=status.HTTP_200_OK)
async def sign_in(body: SignInSchema):
    return await sign_in_user(body)

@router.post('/layouts', status_code=status.HTTP_201_CREATED)
async def save_layout(body: SaveLayoutSchema, current_user: TokenPayload = Depends(get_current_user)):
    return await save_new_layout(body, current_user)

@router.get('/layouts', status_code=status.HTTP_200_OK)
async def get_my_layouts(current_user: TokenPayload = Depends(get_current_user)):
    return await get_user_layouts(current_user)

@router.delete('/layouts/{id}', status_code=status.HTTP_200_OK)
async def delete_layout(id: str, current_user: TokenPayload = Depends(get_current_user)):
    return await delete_user_layout(id, current_user)

@router.put('/layouts/{id}', status_code=status.HTTP_200_OK)
async def update_layout(id: str, body: SaveLayoutSchema, current_user: TokenPayload = Depends(get_current_user)):
    return await update_user_layout(id, body, current_user)

@router.get('/companies', status_code=status.HTTP_200_OK)
async def get_companies():
    try:
        path = anyio.Path("companies_data.json")
        if not await path.exists():
            raise HTTPException(status_code=404, detail="Companies data file not found")
        
        async with await path.open("r", encoding="utf-8") as file:
            content = await file.read()
            data = json.loads(content)
        return JSONResponse(content=data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))