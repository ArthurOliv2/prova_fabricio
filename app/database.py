import motor.motor_asyncio
import os

MONGO_DETAILS = os.getenv("MONGO_DETAILS", "mongodb://db:27017")

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_DETAILS)
database = client.cafeteria
cafe_collection = database.get_collection("graos_collection")

def cafe_helper(cafe) -> dict:
    return {
        "id": str(cafe["_id"]),
        "nome": cafe["nome"],
        "origem": cafe["origem"],
        "torra": cafe["torra"],
        "pontuacao": cafe["pontuacao"],
    }