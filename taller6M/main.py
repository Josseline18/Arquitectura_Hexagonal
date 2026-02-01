from fastapi import FastAPI
from usuarios.infrastructure.api import usuarios_endpoints
from pedidos.infrastructure.api import pedidos_endpoints

app = FastAPI(title="API Simple de Usuarios y Pedidos")

# Incluir routers
app.include_router(usuarios_endpoints.router)
app.include_router(pedidos_endpoints.router)

@app.get("/")
def read_root():
    return {"message": "API de Usuarios y Pedidos"}

