import re

def extract_intel(history):
    text = " ".join([h["content"] for h in history])

    bank_accounts = re.findall(r"\b\d{9,18}\b", text)
    upi_ids = re.findall(r"[a-zA-Z0-9.\-_]{2,}@[a-zA-Z]{2,}", text)
    urls = re.findall(r"https?://\S+", text)

    return {
        "bank_accounts": list(set(bank_accounts)),
        "upi_ids": list(set(upi_ids)),
        "phishing_urls": list(set(urls))
    }
