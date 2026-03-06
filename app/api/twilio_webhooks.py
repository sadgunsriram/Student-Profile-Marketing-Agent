from fastapi import APIRouter, Request
from fastapi.responses import Response
from app.db.session import SessionLocal
from app.db.crud import complete_call, get_call_log_by_sid
from app.services.response_handler import handle_yes_response, handle_no_response
from app.services.call_orchestrator import start_next_call

router = APIRouter()


# --------------------------------------------------
# 🎤 Student ANSWERED → Treat as YES
# --------------------------------------------------
@router.post("/twilio/voice")
async def voice_response(request: Request):

    form = await request.form()
    call_sid = form.get("CallSid")

    if not call_sid:
        return Response("<Response><Hangup/></Response>", media_type="application/xml")

    db = SessionLocal()

    try:
        log = get_call_log_by_sid(db, call_sid)

        if log and log.call_status != "completed":
            complete_call(db, call_sid, "YES")
            handle_yes_response(log)

    finally:
        db.close()


# --------------------------------------------------
# 📡 STUDENT CALL STATUS HANDLER
# --------------------------------------------------
@router.post("/twilio/status")
async def status_callback(request: Request):

    form = await request.form()

    call_sid = form.get("CallSid")
    call_status = form.get("CallStatus")

    db = SessionLocal()

    try:
        log = get_call_log_by_sid(db, call_sid)

        if not log:
            return ""

        if call_status in ["busy", "failed", "no-answer", "canceled"]:
            if log.call_status != "completed":
                complete_call(db, call_sid, "NO")
                handle_no_response(log)

        if call_status == "completed":
            result = start_next_call()

            if result.get("status") == "ALL_CALLS_COMPLETED":
                print("🎯 All students processed.")

    finally:
        db.close()

    return ""

