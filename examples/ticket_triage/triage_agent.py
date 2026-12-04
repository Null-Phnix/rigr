"""A small support-ticket triage agent used to show Rigr end to end.

It is rule based so the example runs offline. A model-backed agent plugs in
the same way: one function that takes a dict and returns a dict.
"""


def run(ticket: dict) -> dict:
    text = ticket["subject"].lower() + " " + ticket["body"].lower()
    if any(word in text for word in ("refund", "charged", "invoice")):
        queue = "billing"
    elif any(word in text for word in ("error", "crash", "500")):
        queue = "engineering"
    else:
        queue = "support"
    priority = "high" if "urgent" in text or "down" in text else "normal"
    return {"queue": queue, "priority": priority}
