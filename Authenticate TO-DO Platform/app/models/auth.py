from pydantic import BaseModel, EmailStr, Field, field_validator, ValidationInfo


class Login(BaseModel):
    email: EmailStr
    password: str = Field(...,min_length=6, max_length=100)

class Registration(BaseModel):
    username: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(...,min_length=6, max_length=100)
    confirm_password: str = Field(...,min_length=6, max_length=100)

    @field_validator("confirm_password")
    @classmethod
    def confirm_password_validator(cls, v, info: ValidationInfo):
        if not v:
            raise ValueError("Password cannot be empty")
        if "password" in info.data and v != info.data["password"]:
            raise ValueError("Password does not match")
        return v




