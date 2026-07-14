from src.preprocess import load_data
from src.assistant import answer_question

df = load_data("data/15_jun_logs.csv")

while True:

    question = input("Ask a question (type exit to quit): ")

    if question.lower() == "exit":
        break

    answer = answer_question(question, df)

    print(answer)