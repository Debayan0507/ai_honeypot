import os
import time
from fastapi import FastAPI, Header, HTTPException
from dotenv import load_dotenv

from detector import detect_scam
from agent import agent_reply
from memory import store_message, get_history
from extractor import extract_intel

# Load env variables
load_dotenv()

API_KEY = os.getenv("HONEYPOT_API_KEY")

app = FastAPI()

# Store scam sessions
scam_sessions = set()


@app.get("/")
def root():
    return {"status": "AI Honeypot API Running"}


@app.get("/honeypot")
def honeypot_info():
    return {
        "status": "Active",
        "message": "Send POST request with conversation data"
    }


@app.post("/honeypot")
def honeypot(data: dict, x_api_key: str = Header(default=None)):

    # Optional API key check (hackathon-safe)
    if API_KEY:
        if x_api_key != API_KEY:
            raise HTTPException(status_code=401, detail="Unauthorized")

    # Safe field extraction
    convo_id = data.get("conversation_id")
    message = data.get("message")

    if not convo_id or not message:
        raise HTTPException(
            status_code=400,
            detail="conversation_id and message are required"
        )

    start_time = time.time()

    # Store user message
    store_message(convo_id, "user", message)

    history = get_history(convo_id)

    # Scam detection
    if convo_id in scam_sessions:
        is_scam = True
    else:
        is_scam = detect_scam(history)
        if is_scam:
            scam_sessions.add(convo_id)

    # Agent activation
    if is_scam:
        reply = agent_reply(history)
        intel = extract_intel(history)
    else:
        reply = "Okay, can you explain more?"
        intel = {
            "bank_accounts": [],
            "upi_ids": [],
            "phishing_urls": []
        }

    # Store assistant reply
    store_message(convo_id, "assistant", reply)

    return {
        "is_scam": is_scam,
        "agent_activated": is_scam,
        "reply": reply,
        "engagement": {
            "turns": len(history),
            "duration_seconds": int(time.time() - start_time)
        },
        "extracted_intelligence": intel
    }
