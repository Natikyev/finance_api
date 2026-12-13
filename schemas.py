"""Pydantic models for input and output."""

import datetime as dt
import re
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class RecordCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    amount: float = Field(gt=0)
    type: Literal["income", "expense"]
    date: dt.date
    category: str = Field(min_length=1)

    @field_validator("date", mode="before")
    @classmethod
    def check_date_format(cls, value: object) -> object:
        """Accept only YYYY-MM-DD strings (or date objects)."""
        if isinstance(value, dt.date):
            return value
        if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            return value
        raise ValueError("date must be in YYYY-MM-DD format")


class RecordResponse(RecordCreate):
    id: int
