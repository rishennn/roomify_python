from pydantic import EmailStr
from models.layout_model import PythonicBaseModel

class SignUpSchema(PythonicBaseModel):
    username: str
    email: EmailStr
    password: str

class SignInSchema(PythonicBaseModel):
    email: EmailStr
    password: str