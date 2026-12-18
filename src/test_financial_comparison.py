
from src.financial_comparison import FinancialComparison


def main():

    print("\n========== FINANCIAL COMPARISON TEST ==========")

    comparison = FinancialComparison()

    questions = [
        "What was the consolidated revenue from operations growth?",
        "What was the consolidated total assets growth?",
        "What was the standalone profit after tax growth?",
        "Compare consolidated total expenses in FY2024 and FY2025."
    ]

    for question in questions:

        print(f"\nQuestion: {question}")

        answer = comparison.answer_question(question)

        print(f"\nAnswer:\n{answer}")

        print("\n" + "-" * 60)

    print("\n========== TEST COMPLETED ==========")


if __name__ == "__main__":
    main()
