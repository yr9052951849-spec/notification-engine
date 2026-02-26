from fastapi import FastAPI
from models import NotificationEvent
from decision_engine import evaluate_notification
from storage import user_history, user_messages

app = FastAPI()


@app.post("/evaluate")
def evaluate(event: NotificationEvent):
    decision, reason = evaluate_notification(event)
    return {
        "decision": decision,
        "reason": reason
    }


@app.post("/reset")
def reset_memory():
    user_history.clear()
    user_messages.clear()
    return {"status": "Memory Cleared"}