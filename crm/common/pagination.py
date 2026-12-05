from typing import Generic, TypeVar, Optional, List
from pydantic import BaseModel, Field


class PaginationParams(BaseModel):
    ...


class PagindationResponse(Generic[TypeVar("T")], BaseModel):
    ...