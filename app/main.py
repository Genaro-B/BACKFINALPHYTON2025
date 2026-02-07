from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import Base, engine

from app.routes.product_routes import router as product_router
from app.routes.category_route import router as category_router
from app.routes.client_routes import router as client_router
from app.routes.order_routes import router as order_router
from app.routes.order_detail_routes import router as order_detail_router
from app.routes.metrics_routes import router as metrics_router
from app.routes.auth_routes import router as auth_router 


# Crear tablas en la base de datos
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI E-commerce")


# CORS (permite conexión con el frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Rutas
app.include_router(product_router)
app.include_router(category_router)
app.include_router(client_router)
app.include_router(order_router)
app.include_router(order_detail_router)
app.include_router(metrics_router)
app.include_router(auth_router)


# Endpoint raíz
@app.get("/")
def root():
    return {"message": "API funcionando ✔️"}
