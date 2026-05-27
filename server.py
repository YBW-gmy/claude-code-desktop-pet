import asyncio
import threading
from typing import Any
import uvicorn
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from state_manager import state
from config import HTTP_HOST, HTTP_PORT, REQUEST_TIMEOUT_SECONDS

app = FastAPI()


class PermissionPayload(BaseModel):
    hook_event_name: str = ""
    tool_name: str = "unknown"
    tool_input: Any = {}


class SubmitResponse(BaseModel):
    request_id: str
    status: str
    queue_position: int


class DecisionResponse(BaseModel):
    permissionDecision: str


@app.post("/submit", response_model=SubmitResponse)
async def submit_request(payload: PermissionPayload):
    req = state.submit(payload.model_dump())
    return SubmitResponse(
        request_id=req.request_id,
        status="pending",
        queue_position=state.pending_count,
    )


@app.get("/wait/{request_id}", response_model=DecisionResponse)
async def wait_for_decision(request_id: str):
    decision = await asyncio.to_thread(
        state.wait_for_decision, request_id, REQUEST_TIMEOUT_SECONDS
    )
    if decision is None:
        state.cleanup(request_id)
        return DecisionResponse(permissionDecision="deny")
    state.cleanup(request_id)
    return DecisionResponse(permissionDecision=decision)


@app.post("/notify")
async def notify(payload: PermissionPayload):
    req = state.submit_notification(payload.model_dump())
    return {"request_id": req.request_id, "status": "notified"}


@app.get("/health")
async def health():
    return {"status": "ok", "pending": state.pending_count}


def run_server():
    uvicorn.run(app, host=HTTP_HOST, port=HTTP_PORT, log_level="warning")


def start_server_thread():
    t = threading.Thread(target=run_server, daemon=True)
    t.start()
    return t
