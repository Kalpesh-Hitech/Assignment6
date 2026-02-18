from re import S

from pydantic import BaseModel, EmailStr


class UserLogin(BaseModel):
    email:EmailStr
    password:str

class DeActive(BaseModel):
    email:EmailStr
    token:str

class ChangePassword(BaseModel):
    email:EmailStr
    old_password:str
    new_password:str
    token:str

class ChangeEmail(BaseModel):
    email:EmailStr
    password:str
    otp:str

class ForgetPassword(BaseModel):
    email:EmailStr

class ResetPassword(BaseModel):
    email:EmailStr
    new_password:str
    