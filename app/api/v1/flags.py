from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter(tags=["flags"])

class FeatureFlag(BaseModel):
    key: str
    enabled: bool

# In-memory store for now (later: DB)
FLAGS: dict[str, FeatureFlag] = {}

@router.get("/flags", response_model=List[FeatureFlag])
def list_flags():
    return list(FLAGS.values())

@router.post("/flags", response_model=FeatureFlag)
def create_flag(flag: FeatureFlag):
    FLAGS[flag.key] = flag
    return flag
