def detect_intent(question):

    question = question.lower()

    if any(word in question for word in [
        "battery",
        "battery health",
        "battery condition",
        "battery status"
    ]):
        return "battery"

    elif any(word in question for word in [
        "solar",
        "pv",
        "pv current",
        "solar current",
        "solar generation"
    ]):
        return "pv"

    elif any(word in question for word in [
        "load",
        "load status"
    ]):
        return "load"

    elif any(word in question for word in [
        "summary",
        "overall",
        "system",
        "business"
    ]):
        return "summary"

    else:
        return "unknown"