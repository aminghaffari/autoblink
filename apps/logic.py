def decide_signal(distance: int, turn: str):
    if turn not in ["left", "right"]:
        return None

    if distance <= 80 and distance > 20:
        return f"PREPARE_{turn.upper()}"

    if distance <= 20:
        return f"SIGNAL_{turn.upper()}"

    return "NO_ACTION"
