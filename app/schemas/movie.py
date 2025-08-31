from typing import Optional
from pydantic import BaseModel, Field, field_validator

class MovieBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=255)
    director: Optional[str] = Field(None, max_length=255)
    releaseYear: Optional[int] = Field(None, ge=1888, le=2100)
    genre: Optional[str] = Field(None, max_length=100)
    rating: Optional[float] = Field(None, ge=1, le=10)

    @field_validator("title")
    @classmethod
    def title_strip(cls, v: str) -> str:
        return v.strip()

class MovieCreate(MovieBase):
    title: str

class MovieUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    director: Optional[str] = Field(None, max_length=255)
    releaseYear: Optional[int] = Field(None, ge=1888, le=2100)
    genre: Optional[str] = Field(None, max_length=100)
    rating: Optional[float] = Field(None, ge=1, le=10)

class MovieOut(BaseModel):
    id: str
    title: str
    director: Optional[str]
    releaseYear: Optional[int]
    genre: Optional[str]
    rating: Optional[float]

    model_config = {"from_attributes": True}
