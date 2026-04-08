from fastapi import FastAPI
from app.routes import router as CafeRouter

app = FastAPI(title="API de Cafés Especiais")

app.include_router(CafeRouter, tags=["Cafes"], prefix="/cafes")

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Bem-vindo à API de Gerenciamento de Cafés!"}