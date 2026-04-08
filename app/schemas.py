def cafe_entity(item) -> dict:
    return {
        "id": str(item["_id"]),
        "nome": item["nome"],
        "origem": item["origem"],
        "torra": item["torra"],
        "pontuacao": item["pontuacao"],
    }

def cafes_entity(entity) -> list:
    return [cafe_entity(item) for item in entity]