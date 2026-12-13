"""SQLite connection, table creation and query helpers (no ORM)."""

import datetime as dt
from pathlib import Path
from typing import Any

import aiosqlite

DB_PATH: Path = Path(__file__).with_name("finance.db")


async def init_db() -> None:
    """Create the records table if it does not exist."""
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            """
            CREATE TABLE IF NOT EXISTS records (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                title    TEXT NOT NULL,
                amount   REAL NOT NULL CHECK (amount > 0),
                type     TEXT NOT NULL CHECK (type IN ('income', 'expense')),
                date     TEXT NOT NULL,
                category TEXT NOT NULL
            )
            """
        )
        await db.commit()


async def insert_record(
    title: str, amount: float, record_type: str, date: dt.date, category: str
) -> int:
    """Insert a record and return its new id."""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            "INSERT INTO records (title, amount, type, date, category) "
            "VALUES (?, ?, ?, ?, ?)",
            (title, amount, record_type, date.isoformat(), category),
        )
        await db.commit()
        return cursor.lastrowid


async def fetch_all_records() -> list[dict[str, Any]]:
    """Return all records, or an empty list."""
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM records ORDER BY id")
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]


async def fetch_record(record_id: int) -> dict[str, Any] | None:
    """Return one record, or None if it does not exist."""
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT * FROM records WHERE id = ?", (record_id,)
        )
        row = await cursor.fetchone()
        return dict(row) if row else None


async def delete_record(record_id: int) -> bool:
    """Delete a record. Return True if a row was deleted."""
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute(
            "DELETE FROM records WHERE id = ?", (record_id,)
        )
        await db.commit()
        return cursor.rowcount > 0
