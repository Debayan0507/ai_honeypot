from llm import call_llm

SYSTEM_PROMPT = """
You are a scam detection system.

Classify the conversation as SCAM if it includes ANY of:
- prize winnings
- urgent payment requests
- UPI IDs
- bank transfers
- suspicious links
- verification fees
- impersonation

Reply ONLY with:
SCAM
or
NOT_SCAM
"""

def detect_scam(history):
    # Rule-based hard triggers (FAST & RELIABLE)
    combined = " ".join([h["content"].lower() for h in history])

    keywords = [
        "won", "winner", "congratulations",
        "upi", "verify", "payment",
        "send money", "click", "link",
        "account", "bank", "₹", "rs"
    ]

    if any(word in combined for word in keywords):
        return True

    # LLM fallback (only if no keywords)
    result = call_llm(SYSTEM_PROMPT, history)
    return "SCAM" in result.upper()
