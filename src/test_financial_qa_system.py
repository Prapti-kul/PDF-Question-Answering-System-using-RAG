
from src.financial_qa_system import FinancialQASystem

def main():

    print("\n========== FINANCIAL QA SYSTEM ==========")

    # Initialize the complete QA system
    qa_system = FinancialQASystem()

    # Test questions
    questions = [
    "What were the consolidated total assets in FY2025?",
    "What was the standalone profit after tax in FY2025?",
    "What was the consolidated revenue from operations growth?",
    "What was the consolidated total assets growth?",
    "What were the total liabilities in FY2025?",
    "What was the total equity growth?",
    "Explain the consolidated balance sheet of Bajaj Finance."
    ]

    # Process each question
    for question in questions:

        print(f"\nQuestion: {question}")

        answer = qa_system.ask(question)

        print("\nAnswer:")
        print(answer)

        print("\n" + "-" * 60)

    print("\n========== TEST COMPLETED ==========")

if __name__ == "__main__":
    main()