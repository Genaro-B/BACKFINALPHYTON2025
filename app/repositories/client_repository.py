import time
from sqlalchemy.orm import Session
from app.models.client_model import Client
from app.schemas.client_schema import ClientCreate, ClientUpdate
from app.core.metrics import track_db_call


class ClientRepository:

    @staticmethod
    def get_all(db: Session):
        start = time.time()

        clients = db.query(Client).all()

        track_db_call(start)
        return clients

    @staticmethod
    def get_by_id(db: Session, client_id: int):
        start = time.time()

        client = db.query(Client).filter(Client.id == client_id).first()

        track_db_call(start)
        return client

    @staticmethod
    def create(db: Session, data: ClientCreate):
        new_client = Client(**data.dict())
        db.add(new_client)
        db.commit()
        db.refresh(new_client)
        return new_client

    @staticmethod
    def update(db: Session, client: Client, data: ClientUpdate):
        for key, value in data.dict(exclude_unset=True).items():
            setattr(client, key, value)

        db.commit()
        db.refresh(client)
        return client

    @staticmethod
    def delete(db: Session, client: Client):
        db.delete(client)
        db.commit()
        return True
