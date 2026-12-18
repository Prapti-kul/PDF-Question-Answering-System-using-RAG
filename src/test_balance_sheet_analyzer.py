
from src.balance_sheet_analyzer import BalanceSheetAnalyzer


def main():

    print("\n========== BALANCE SHEET ANALYZER TEST ==========\n")

    analyzer = BalanceSheetAnalyzer()

    print("\n1. FY2025 Balance Sheet")
    print(analyzer.get_balance_sheet("fy2025").to_string(index=False))

    print("\n2. FY2025 Validation")
    print(analyzer.validate_balance_sheet("fy2025"))

    print("\n3. FY2024 Validation")
    print(analyzer.validate_balance_sheet("fy2024"))

    print("\n4. Total Assets Growth")
    print(analyzer.calculate_change("Total assets"))

    print("\n5. Total Liabilities Growth")
    print(analyzer.calculate_change("Total liabilities"))

    print("\n6. Balance Sheet Summary")
    print(analyzer.generate_summary("fy2025"))

    print("\n7. Question Answering")
    questions = [
        "What are total assets in FY2025?",
        "What are total liabilities in FY2024?",
        "What is the total equity in FY2025?",
        "Explain the balance sheet for FY2025."
    ]

    for question in questions:
        print(f"\nQuestion: {question}")
        print(f"Answer: {analyzer.answer_question(question)}")

    print("\n========== TEST COMPLETED ==========\n")


if __name__ == "__main__":
    main()
