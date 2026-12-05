from typing import Generic, TypeVar, Optional, List
from pydantic import BaseModel, Field


class PaginationParams(BaseModel):
    limit: Optional[int] = Field(default=10, ge=1, le=100, description="Entries on a page")


class PagindationResponse(Generic[TypeVar("T")], BaseModel):
    ...