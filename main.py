"""Create the app, register the router and middleware."""

import time
from collections.abc import AsyncIterator, Awaitable, Callable
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, Request, Response

import database
from auth import verify_token
from routers import records


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    """Create the table on startup."""
    await database.init_db()
    yield


app = FastAPI(title="Finance API", lifespan=lifespan)


@app.middleware("http")
async def log_requests(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    """Print method, path, status code and time taken."""
    start = time.perf_counter()
    status_code = 500
    try:
        response = await call_next(request)
        status_code = response.status_code
        return response
    finally:
        duration = (time.perf_counter() - start) * 1000
        print(f"{request.method} {request.url.path} {status_code} {duration:.2f} ms")


app.include_router(records.router, dependencies=[Depends(verify_token)])
