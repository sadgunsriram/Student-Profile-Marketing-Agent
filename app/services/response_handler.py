# app/services/response_handeler.py

import requests
import logging
from app.config import YES_API_URL, NO_API_URL

logging.basicConfig(level=logging.INFO)


# --------------------------------------------------
# ✅ HANDLE YES RESPONSE
# --------------------------------------------------
def handle_yes_response(call_log):
    print("✅ Student Available")

    payload = {
        "student_id": call_log.student_id,
        "call_sid": call_log.call_sid,
        "response": "YES"
    }

    if YES_API_URL:
        try:
            response = requests.post(YES_API_URL, json=payload, timeout=10)
            response.raise_for_status()
            logging.info(f"YES API Success: {response.text}")
        except requests.exceptions.RequestException as e:
            logging.error(f"YES API Failed: {e}")
    else:
        logging.warning("YES_API_URL not configured in .env")


# --------------------------------------------------
# ❌ HANDLE NO RESPONSE
# --------------------------------------------------
def handle_no_response(call_log):
    print("❌ Student Unavailable")

    payload = {
        "student_id": call_log.student_id,
        "call_sid": call_log.call_sid,
        "response": "NO"
    }

    if NO_API_URL:
        try:
            response = requests.post(NO_API_URL, json=payload, timeout=10)
            response.raise_for_status()
            logging.info(f"NO API Success: {response.text}")
        except requests.exceptions.RequestException as e:
            logging.error(f"NO API Failed: {e}")
    else:
        logging.info("NO_API_URL not configured yet.")
