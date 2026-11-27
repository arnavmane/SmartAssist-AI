from backend.preprocessor import preprocess
from backend.intent_classifier import classify_intent
from backend.response_handler import generate_response
def main():
    print("""================================================================
SmartAssist AI
================================================================
""")
    print("Hello! Welcome to SmartAssist")
    print("Type exit to end the conversation")

    while True:
        message = input("You: ")
        cleaned_message = preprocess(message)

        if cleaned_message == 'exit':
            print("Thank you for using SmartAssist, Have a Good Day!")
            break

        intent = classify_intent(cleaned_message)
        response = generate_response(intent)
        print("SmartAssist:", response)


if __name__ == "__main__":
    main()