
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token:str
    token_type:str

class UserProfile(BaseModel):
    id:int
    email:EmailStr

class UserOtp(BaseModel):
    email:EmailStr
    otp:str

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class DeActive(BaseModel):
    email:EmailStr

class ChangePassword(BaseModel):
    old_password:str
    new_password:str

class ChangeEmail(BaseModel):
    email:EmailStr
    otp:str

class ForgetPassword(BaseModel):
    email:EmailStr

class ResetPassword(BaseModel):
    new_password:str
