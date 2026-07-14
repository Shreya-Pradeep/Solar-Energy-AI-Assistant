from src.business import (
    get_battery_health,
    get_pv_summary,
    get_load_summary,
    get_full_summary,
)

from src.intent import detect_intent


def answer_question(question, df):

    intent = detect_intent(question)

    if intent == "battery":
        return get_battery_health(df)

    elif intent == "pv":
        return get_pv_summary(df)

    elif intent == "load":
        return get_load_summary(df)

    elif intent == "summary":
        return get_full_summary(df)

    else:
        return "Sorry, I couldn't understand the question."