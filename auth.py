"""Token check through the X-Token header."""

import os
import secrets

from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader

API_TOKEN: str = os.getenv("API_TOKEN", "secret-token-123")

token_header = APIKeyHeader(name="X-Token", auto_error=False)


def verify_token(token: str | None = Security(token_header)) -> None:
    """Raise 401 if the token is missing or wrong."""
    if token is None or not secrets.compare_digest(token.encode(), API_TOKEN.encode()):
        raise HTTPException(status_code=401, detail="Invalid or missing X-Token")
