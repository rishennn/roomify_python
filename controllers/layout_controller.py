from fastapi import HTTPException, status
from beanie import PydanticObjectId

from models.layout_model import Layout
from schemas.layout_schema import SaveLayoutSchema
from middleware.auth_middleware import TokenPayload

async def save_new_layout(data: SaveLayoutSchema, current_user: TokenPayload):
    try:
        user_id_str = getattr(current_user, "userId", None) or getattr(current_user, "id", None)
        if not user_id_str:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={"message": "Unauthorized: User ID not found"}
            )
        
        new_layout = Layout(
            name=data.name,
            room_width=data.room_width,
            room_height=data.room_height,
            furniture=data.furniture,
            user_id=PydanticObjectId(user_id_str)
        )
        await new_layout.insert()

        return {
            "message": "Layout saved successfully",
            "layout": new_layout
        }
    except HTTPException as he:
        raise he
    except Exception as error:
        print("CRITICAL BACKEND ERROR IN SAVE_LAYOUT:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "Internal server error", "error": str(error)}
        )

async def get_user_layouts(current_user: TokenPayload):
    try:
        user_id_str = getattr(current_user, "userId", None) or getattr(current_user, "id", None)
        if not user_id_str:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"message": "Unauthorized"})
            
        layouts = await Layout.find(Layout.user_id == PydanticObjectId(user_id_str)).to_list()
        return layouts
    except Exception as error:
        print("CRITICAL BACKEND ERROR IN GET_MY_LAYOUTS:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "Internal server error", "error": str(error)}
        )

async def delete_user_layout(id: str, current_user: TokenPayload):
    try:
        if not id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={"message": "Layout ID is required"})
        
        user_id_str = getattr(current_user, "userId", None) or getattr(current_user, "id", None)
        if not user_id_str:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={"message": "Unauthorized"})

        layout = await Layout.find_one(
            Layout.id == PydanticObjectId(id), 
            Layout.user_id == PydanticObjectId(user_id_str)
        )
        if not layout:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"message": "Layout not found or access denied"}
            )

        await layout.delete()
        return {"message": "Layout deleted successfully", "id": id}
        
    except HTTPException as he:
        raise he
    except Exception as error:
        print("CRITICAL BACKEND ERROR IN DELETE_LAYOUT:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "Internal server error", "error": str(error)}
        )

async def update_user_layout(id: str, data: SaveLayoutSchema, current_user: TokenPayload):
    try:
        if not id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail={"message": "Layout ID is required"}
            )
        
        user_id_str = getattr(current_user, "userId", None) or getattr(current_user, "id", None)
        if not user_id_str:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, 
                detail={"message": "Unauthorized"}
            )

        layout = await Layout.find_one(
            Layout.id == PydanticObjectId(id), 
            Layout.user_id == PydanticObjectId(user_id_str)
        )
        
        if not layout:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"message": "Layout not found or access denied"}
            )

        await layout.set({
            Layout.name: data.name,
            Layout.room_width: data.room_width,
            Layout.room_height: data.room_height,
            Layout.furniture: data.furniture
        })

        return {
            "message": "Layout updated successfully",
            "layout": layout
        }
        
    except HTTPException as he:
        raise he
    except Exception as error:
        print("CRITICAL BACKEND ERROR IN UPDATE_LAYOUT:", error)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={"message": "Internal server error", "error": str(error)}
        )