import re
import json
from http.client import HTTPException
from embed_adapter import local
from context import rules, encode, reopen, pack

def messages(snapshot):
    x = reopen(snapshot)
    if x["status"] != "EVIDENCE_ONLY":
        raise ValueError("No usable context")
    data = {k: x[k] for k in ("question", "evidence")}
    return [dict(role="system", content=rules),
            dict(role="user", content=encode(data))]

def confirm(name, pin, send):
    if (not re.fullmatch(r"[\w./-]+:[\w.-]+", name)
            or "cloud" in name.lower()
            or not re.fullmatch("[a-f0-9]{64}", pin)):
        raise ValueError("Check settings")
    inventory = send("/api/tags")["models"]
    matches = [m for m in inventory if m["name"] == name]
    if (len(matches) != 1 or matches[0]["digest"] != pin
            or matches[0].get("remote_host")
            or matches[0].get("remote_model")):
        raise ValueError("Local model mismatch")

def request(snapshot, name, pin, send=local):
    confirm(name, pin, send)
    body = dict(model=name, messages=messages(snapshot),
                stream=False, format="json",
                options={"num_predict": 600})
    answer = send("/api/chat", body)
    confirm(name, pin, send)
    msg = answer["message"]
    raw = msg["content"]
    if (answer["model"] != name or msg["role"] != "assistant"
            or answer["done"] is not True
            or answer.get("done_reason") == "length"
            or msg.get("tool_calls")
            or type(raw) != str or not raw.strip()
            or len(raw) > 6000):
        raise ValueError("Invalid reply")
    return raw

def attempt(snapshot, name="", pin="", send=local):
    state = reopen(snapshot)["status"]
    if state != "EVIDENCE_ONLY" or not name:
        return state, None
    try:
        raw = request(snapshot, name, pin, send)
    except (OSError, HTTPException):
        return "MODEL_UNAVAILABLE", None
    except (KeyError, TypeError, ValueError,
            AttributeError, RecursionError):
        return "HOLD_FOR_REVIEW", None
    return "UNVERIFIED", raw
