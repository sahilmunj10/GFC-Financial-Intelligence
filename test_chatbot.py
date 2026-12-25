
from chatbot import load_data, answer_question

df = load_data()

test_questions = [
    "What is Microsoft's revenue in 2025?",
    "Show Tesla's net income in 2024",
    "What are Apple's total assets in 2023?",
    "Compare revenue in 2025",
    "Show Apple's operating cash flow in 2025",
    "What is Microsoft's revenue?"
]

for question in test_questions:
    print("\nQuestion:", question)
    print("Answer:", answer_question(question, df))
