def detect_intent(question):

    question = question.lower().strip()

    intents = {

        "battery": [
            "battery",
            "battery health",
            "battery condition",
            "battery status",
            "battery voltage",
            "how is my battery",
            "is battery healthy",
            "battery performance"
        ],

        "pv": [
            "solar",
            "pv",
            "solar generation",
            "pv current",
            "solar current",
            "solar output",
            "solar performance",
            "solar energy",
            "how much solar",
            "peak solar",
            "highest solar"
        ],

        "load": [
            "load",
            "load current",
            "load status",
            "power consumption",
            "system load",
            "electric load"
        ],

        "forecast": [
            "forecast",
            "future",
            "predict",
            "prediction",
            "tomorrow",
            "next",
            "future generation",
            "future solar"
        ],

        "summary": [
            "summary",
            "overall",
            "system",
            "business",
            "report",
            "system report",
            "system summary",
            "overall status",
            "overall performance",
            "how is my solar system"
        ],

        "help": [
        "help",
        "commands",
        "options",
        "what can you do",
        "what are your features",
        "how can you help",
        "available commands"
    ],
 }

    for intent, keywords in intents.items():

        if any(keyword in question for keyword in keywords):
            return intent

    return "unknown"