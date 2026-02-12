from pydantic import BaseModel, validator
from typing import List

class SummaryResponse(BaseModel):
    title: str
    summary: str
    key_points: List[str]
    source_quality: str

    @validator("source_quality")
    def validate_quality(cls, v):
        if v not in {"High", "Medium", "Low"}:
            raise ValueError("Invalid source_quality")
        return v
