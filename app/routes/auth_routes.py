from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.auth_service import login as login_service

router = APIRouter(
    prefix="/auth",      # opcional, para que todos los endpoints tengan /auth adelante
    tags=["Auth"]        # esto hace que en Swagger salga con ese nombre
)

# Modelo para recibir datos de login
class LoginRequest(BaseModel):
    email: str
    password: str

@router.post("/login")
def login(request: LoginRequest):
    result = login_service(request.email, request.password)
    if not result:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    return result
