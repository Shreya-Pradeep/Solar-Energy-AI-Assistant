from src.gemini_helper import ask_gemini

question = input("Ask Gemini: ")

answer = ask_gemini(question)

print("\nGemini says:\n")

print(answer)