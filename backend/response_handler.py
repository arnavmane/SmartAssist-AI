def generate_response(intent):
    responses = {
        "greeting": "Hello! How can I help you today?",
        "faq": "Sure! What would you like to know?",
        "complaint": "I'm sorry about your experience. How can I help resolve this?",
        "technical_issue": "I'm sorry you're facing a technical issue. Could you provide more details?",
        "escalation": "I'll help you connect with our human support team.",
        "unknown": "I'm not sure I understand. Could you explain your issue?"
    }

    return responses.get(intent, responses["unknown"])

print(generate_response("no"))