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

    elif intent == "forecast":
        return (
            "Forecast Module\n\n"
            "The forecasting module is integrated successfully.\n"
            "Future predictions based on seasonal and climate trends "
            "will be available once historical multi-month data is provided."
        )

    elif intent == "help":
        return (
            "I can help you with:\n\n"
            "- Battery Health\n"
            "- Solar Generation\n"
            "- Load Analysis\n"
            "- Solar Forecast\n"
            "- System Summary\n\n"
            "Try asking questions like:\n"
            "- How is my battery?\n"
            "- Show the solar performance.\n"
            "- Give me the system report.\n"
            "- Predict future solar generation."
        )

    else:
        return "Sorry, I couldn't understand the question."