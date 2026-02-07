from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.repositories.client_repository import ClientRepository
from app.schemas.client_schema import ClientCreate, ClientUpdate

class ClientService:

    @staticmethod
    def get_clients(db: Session):
        return ClientRepository.get_all(db)

    @staticmethod
    def get_client(db: Session, client_id: int):
        client = ClientRepository.get_by_id(db, client_id)
        if not client:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return client

    @staticmethod
    def create_client(db: Session, data: ClientCreate):
        return ClientRepository.create(db, data)

    @staticmethod
    def update_client(db: Session, client_id: int, data: ClientUpdate):
        client = ClientRepository.get_by_id(db, client_id)
        if not client:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return ClientRepository.update(db, client, data)

    @staticmethod
    def delete_client(db: Session, client_id: int):
        client = ClientRepository.get_by_id(db, client_id)
        if not client:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return ClientRepository.delete(db, client)
