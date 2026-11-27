intent_keywords = {
    "escalation": [
        "talk to agent",
        "speak to agent",
        "speak to human",
        "talk to human",
        "human",
        "supervisor",
        "manager",
        "representative",
        "real person",
        "customer support"
    ],

    "technical_issue": [
        "payment failed",
        "login failed",
        "unable to login",
        "cannot login",
        "can't login",
        "not working",
        "error",
        "bug",
        "crashing",
        "crashed",
        "failed",
        "not loading",
        "something went wrong"
    ],

    "complaint": [
        "refund",
        "money back",
        "unsatisfied",
        "unhappy",
        "not satisfied",
        "poor service",
        "terrible service",
        "bad experience",
        "disappointed",
        "complaint"
    ],

    "faq": [
        "how",
        "what",
        "where",
        "when",
        "who",
        "why",
        "how to",
        "pricing",
        "price",
        "working hours",
        "business hours",
        "invoice",
        "account",
        "password",
        "payment methods",
        "delivery",
        "return policy",
        "your name"
    ],

    "greeting": [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good evening",
        "good afternoon",
        "howdy"
    ]
}

def classify_intent(message):
    words = message.split()

    for intent, keywords in intent_keywords.items():
        for keyword in keywords:

            if " " in keyword:
                if keyword in message:
                    return intent
            else:
                if keyword in words:
                    return intent

    return "unknown"