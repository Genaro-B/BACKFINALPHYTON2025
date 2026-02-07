from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.client_schema import ClientCreate, ClientUpdate, ClientResponse
from app.services.client_service import ClientService

router = APIRouter(prefix="/clients", tags=["Clients"])

@router.get("/", response_model=list[ClientResponse])
def get_clients(db: Session = Depends(get_db)):
    return ClientService.get_clients(db)

@router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: int, db: Session = Depends(get_db)):
    return ClientService.get_client(db, client_id)

@router.post("/", response_model=ClientResponse)
def create_client(data: ClientCreate, db: Session = Depends(get_db)):
    return ClientService.create_client(db, data)

@router.put("/{client_id}", response_model=ClientResponse)
def update_client(client_id: int, data: ClientUpdate, db: Session = Depends(get_db)):
    return ClientService.update_client(db, client_id, data)

@router.delete("/{client_id}")
def delete_client(client_id: int, db: Session = Depends(get_db)):
    ClientService.delete_client(db, client_id)
    return {"message": "Cliente eliminado correctamente"}
