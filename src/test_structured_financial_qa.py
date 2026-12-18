
from src.structured_financial_qa import StructuredFinancialQA

def main():

    print("\n========== STRUCTURED FINANCIAL QA ==========")

    qa = StructuredFinancialQA()

    questions = [
        "What were the consolidated total assets in FY2025?",
        "What were the standalone total assets in FY2025?",
        "What was the consolidated profit after tax in FY2024?",
        "What was consolidated revenue from operations in FY2025?",
        "What was consolidated interest income in FY2025?",
        "What were the consolidated loans in FY2025?"
    ]

    for question in questions:

        print(f"\nQuestion: {question}")

        answer = qa.answer_question(question)

        print(f"Answer: {answer}")

    print("\n========== TEST COMPLETED ==========")

if __name__ == "__main__":
    main()