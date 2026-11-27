from backend.preprocessor import preprocess

def main():
    print("""================================================================
SmartAssist AI
================================================================
""")
    print("Hello! Welcome to SmartAssist")
    print("Type exit to end the conversation")

    while True:
        message = input("You: ")
        message = preprocess(message)
        if message == 'exit':
            print("Thank you for using SmartAssist, Have a Good Day!")
            break
        print(message)


if __name__ == "__main__":
    main()