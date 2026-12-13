"""The four /records endpoints."""

from typing import Any

from fastapi import APIRouter, HTTPException

import database
from schemas import RecordCreate, RecordResponse

router = APIRouter(prefix="/records")


@router.post("", status_code=201, response_model=RecordResponse)
async def add_record(record: RecordCreate) -> dict[str, Any]:
    new_id = await database.insert_record(
        record.title, record.amount, record.type, record.date, record.category
    )
    return {"id": new_id, **record.model_dump()}


@router.get("", response_model=list[RecordResponse])
async def list_records() -> list[dict[str, Any]]:
    return await database.fetch_all_records()


@router.get("/{record_id}", response_model=RecordResponse)
async def get_record(record_id: int) -> dict[str, Any]:
    record = await database.fetch_record(record_id)
    if record is None:
        raise HTTPException(status_code=404, detail=f"Record {record_id} not found")
    return record


@router.delete("/{record_id}")
async def remove_record(record_id: int) -> dict[str, str]:
    deleted = await database.delete_record(record_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Record {record_id} not found")
    return {"message": f"Record {record_id} deleted"}
