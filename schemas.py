from pydantic import BaseModel, EmailStr, Field

# Pydantic Model for Validation
class UserCreate(BaseModel):
    name : str = Field(max_length=100, min_length=2)
    email : EmailStr = Field(max_length=100)
    password : str = Field(max_length=100)

    