# mcp-server/main.py
import os
import asyncio
from fastapi import FastAPI, Request, HTTPException, Header
from fastapi.responses import StreamingResponse
from typing import AsyncGenerator

APP = FastAPI()
MCP_API_KEY = os.environ.get("MCP_API_KEY", "")

def verify_api_key(authorization: str | None):
    if not MCP_API_KEY:
        # Daca nu e setata cheia in env, permit acces (dev mode)
        return True
    if not authorization:
        return False
    # Asteptam header format: "Bearer <KEY>"
    parts = authorization.split()
    if len(parts) == 2 and parts[0].lower() == "bearer" and parts[1] == MCP_API_KEY:
        return True
    return False

@APP.middleware("http")
async def api_key_middleware(request: Request, call_next):
    auth_header = request.headers.get("authorization")
    if not verify_api_key(auth_header):
        raise HTTPException(status_code=401, detail="Unauthorized")
    response = await call_next(request)
    return response

# Exemplu de endpoint streaming (Server-Sent Events / newline-delimited)
async def event_stream_generator(prompt: str) -> AsyncGenerator[bytes, None]:
    # Exemplu mock: emite 5 chunk-uri simulate
    for i in range(5):
        chunk = f"data: chunk {i} for prompt {prompt}\n\n"
        yield chunk.encode("utf-8")
        await asyncio.sleep(0.5)
    # La final, semnaleaza terminarea
    yield b"data: [DONE]\n\n"

@APP.get("/v1/stream")
async def stream_endpoint(prompt: str = "hello"):
    return StreamingResponse(event_stream_generator(prompt), media_type="text/event-stream")

# Health check
@APP.get("/health")
async def health():
    return {"status": "ok"}