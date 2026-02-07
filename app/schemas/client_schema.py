from pydantic import BaseModel, EmailStr

class ClientBase(BaseModel):
    name: str
    email: EmailStr
    phone: str | None = None

class ClientCreate(ClientBase):
    pass

class ClientUpdate(BaseModel):
    name: str | None = None
    phone: str | None = None

class ClientResponse(ClientBase):
    id: int

    class Config:
        from_attributes = True
