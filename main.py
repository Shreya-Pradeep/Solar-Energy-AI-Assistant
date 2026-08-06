from src.preprocess import load_data
from src.assistant import answer_question

print("=" * 55)
print("        Solar Energy AI Assistant")
print("=" * 55)
print("Hello! I can help you with:")
print("- Battery Health")
print("- Solar Generation")
print("- Load Analysis")
print("- Solar Forecast")
print("- System Summary")
print("\nType 'exit' anytime to quit.\n")

df = load_data("data/15_jun_logs.csv")

while True:

    question = input("Ask a question: ")

    if question.lower() == "exit":
        print("\nThank you for using Solar Energy AI Assistant!")
        break

    answer = answer_question(question, df)

    print("\n" + answer)
    print("\n" + "-" * 55 + "\n")