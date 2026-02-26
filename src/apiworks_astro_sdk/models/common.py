"""Common response and base request models for py-astro-cloud API."""
from __future__ import annotations

from typing import Any, Generic, Optional, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")


class ApiResp(BaseModel, Generic[T]):
    """API response wrapper. code=0 means success."""
    code: int = Field(..., description="Status code, 0 for success")
    msg: Optional[str] = Field(default=None, description="Message")
    data: Optional[T] = Field(default=None, description="Response payload")
    exe_time: float = Field(default=0, description="Execution time in seconds")


class TimeAndLocation(BaseModel):
    """Time and location for birth/transit point."""
    birth_dt: str = Field(
        ...,
        description="Datetime string, format: 1999-10-17 21:00:00",
    )
    tz: int = Field(8, description="Timezone offset")
    longitude: float = Field(..., description="Longitude")
    latitude: float = Field(..., description="Latitude")
    dst_auto: bool = Field(default=True, description="Auto DST adjustment (China)")
