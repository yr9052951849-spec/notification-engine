# dedupe.py

from difflib import SequenceMatcher

def is_exact_duplicate(msg1: str, msg2: str) -> bool:
    if not msg1 or not msg2:
        return False
    return msg1.strip().lower() == msg2.strip().lower()

def is_near_duplicate(msg1: str, msg2: str, threshold: float = 0.8) -> bool:
    if not msg1 or not msg2:
        return False

    msg1 = msg1.strip().lower()
    msg2 = msg2.strip().lower()

    similarity = SequenceMatcher(None, msg1, msg2).ratio()
    return similarity >= threshold