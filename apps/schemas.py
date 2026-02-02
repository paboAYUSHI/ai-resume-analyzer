from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str

class UserOut(BaseModel):
    id: int
    email: str

    class Config:
        from_attributes = True


class ResumeCreate(BaseModel):
    content: str


class JobCreate(BaseModel):
    description: str


class LoginRequest(BaseModel):
    email: str
    password: str


