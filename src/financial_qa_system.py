
from src.structured_financial_qa import StructuredFinancialQA
from src.financial_comparison import FinancialComparison
from src.balance_sheet_analyzer import BalanceSheetAnalyzer
from src.rag_pipeline import FinancialRAGPipeline
from src.financial_analyzer import FinancialAnalyzer


class FinancialQASystem:

    def __init__(self):

        print("\nInitializing Financial QA System...")

        self.structured_qa = StructuredFinancialQA()
        self.comparison = FinancialComparison()
        self.balance_sheet = BalanceSheetAnalyzer()

        self.rag = FinancialRAGPipeline()
        self.rag.load_index()

        self.analyzer = FinancialAnalyzer(model="llama3")

        print("\nFinancial QA System ready!")

    def ask(self, question):

        question_lower = question.lower().strip()

        if not question_lower:
            return "Please enter a valid financial question."

        comparison_keywords = [
            "growth",
            "compare",
            "comparison",
            "increase",
            "decrease",
            "year-over-year",
            "year over year",
            "yoy"
        ]

        balance_sheet_keywords = [
            "balance sheet",
            "total equity",
            "equity",
            "financial assets",
            "non-financial assets",
            "financial liabilities",
            "non-financial liabilities",
            "debt securities",
            "deposits",
            "subordinated liabilities",
            "other financial liabilities",
            "provisions",
            "borrowings",
            "total liabilities"
        ]

        is_comparison = any(
            keyword in question_lower
            for keyword in comparison_keywords
        )

        is_balance_sheet = any(
            keyword in question_lower
            for keyword in balance_sheet_keywords
        )

        # Step 1: Balance sheet-specific questions
        if is_balance_sheet:

            print("\nSearching balance sheet data...")

            # Handle balance sheet growth questions directly.
            if is_comparison:

                metric_aliases = {
                    "borrowings": "Borrowings (other than debt securities)",
                    "total equity": "Total Equity"
                }

                for alias in sorted(
                    metric_aliases,
                    key=len,
                    reverse=True
                ):
                    if alias in question_lower:

                        metric = metric_aliases[alias]
                        result = self.balance_sheet.calculate_change(
                            metric
                        )

                        if result is not None:

                            growth = result["yoy_growth_percent"]

                            growth_text = (
                                f"{growth:.2f}%"
                                if growth is not None
                                else "Not available"
                            )

                            return (
                                f"{metric} comparison:\n"
                                f"FY2024: Rs. "
                                f"{result['fy2024']:,.2f} crore\n"
                                f"FY2025: Rs. "
                                f"{result['fy2025']:,.2f} crore\n"
                                f"Absolute change: Rs. "
                                f"{result['absolute_change']:,.2f} crore\n"
                                f"YoY growth: {growth_text}\n"
                                f"Source: Annual Report, PDF page "
                                f"{result['page']}."
                            )

            balance_sheet_answer = (
                self.balance_sheet.answer_question(question)
            )

            if balance_sheet_answer:
                return balance_sheet_answer

        # Step 2: Financial comparison questions
        if is_comparison:

            print("\nSearching financial comparison data...")

            comparison_answer = self.comparison.answer_question(
                question
            )

            if (
                comparison_answer
                and not comparison_answer.lower().startswith(
                    "please specify"
                )
                and not comparison_answer.lower().startswith(
                    "metric not found"
                )
            ):
                return comparison_answer

        # Step 3: Exact structured financial metrics
        print("\nSearching structured financial data...")

        structured_answer = self.structured_qa.answer_question(
            question
        )

        if structured_answer:
            return structured_answer

        # Step 4: RAG fallback
        print("\nNo exact structured match. Using RAG...")

        retrieved_chunks = self.rag.retrieve(
            question,
            top_k=4
        )

        if not retrieved_chunks:
            return (
                "I could not find relevant information in the "
                "annual report for this question."
            )

        answer = self.analyzer.generate_answer(
            question,
            retrieved_chunks
        )

        if not answer:
            return (
                "Unable to generate an answer from the retrieved "
                "annual report information."
            )

        return (
            str(answer)
            + "\n\nNote: This is an AI-generated explanation. "
            "Verify important financial figures against the cited "
            "annual report pages."
        )


if __name__ == "__main__":

    qa_system = FinancialQASystem()

    while True:

        question = input(
            "\nEnter your financial question (or type 'exit'): "
        )

        if question.lower().strip() == "exit":
            print("Exiting Financial QA System.")
            break

        print("\nAnswer:")
        print(qa_system.ask(question))
