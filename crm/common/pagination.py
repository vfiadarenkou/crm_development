from typing import Generic, TypeVar, Optional, List
from pydantic import BaseModel, Field


class PaginationParams(BaseModel):
    limit: Optional[int] = Field(default=10, ge=1, le=100, description="Entries on a page")
    offset: Optional[int] = Field(default=0, ge=0, description="Offset for pagination")


class PaginationResponse(Generic[TypeVar("T")], BaseModel):
    items: int
    total: int
    limit: int
    offset: int