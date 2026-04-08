from pydantic import BaseModel, Field
from typing import Optional

class CafeBase(BaseModel):
    nome: str = Field(..., example="Sul de Minas Premium")
    origem: str = Field(..., example="Serra da Mantiqueira")
    torra: str = Field(..., example="Média")
    pontuacao: int = Field(..., ge=0, le=100, example=85)

class CafeCreate(CafeBase):
    pass

class CafeResponse(CafeBase):
    id: str