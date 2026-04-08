from fastapi import APIRouter, Body, HTTPException
from app.database import cafe_collection
from app.models import CafeCreate
from app.schemas import cafe_entity, cafes_entity
from bson import ObjectId

router = APIRouter()

@router.post("/", response_description="Adicionar novo café")
async def create_cafe(cafe: CafeCreate = Body(...)):
    new_cafe = await cafe_collection.insert_one(cafe.dict())
    created_cafe = await cafe_collection.find_one({"_id": new_cafe.inserted_id})
    return cafe_entity(created_cafe)

@router.get("/", response_description="Listar todos os cafés")
async def get_cafes():
    cafes_cursor = cafe_collection.find()
    cafes_list = await cafes_cursor.to_list(length=100)
    return cafes_entity(cafes_list)

@router.delete("/{id}", response_description="Deletar um café")
async def delete_cafe(id: str):
    delete_result = await cafe_collection.delete_one({"_id": ObjectId(id)})
    if delete_result.deleted_count == 1:
        return {"message": "Café deletado com sucesso"}
    raise HTTPException(status_code=404, detail=f"ID {id} não encontrado")