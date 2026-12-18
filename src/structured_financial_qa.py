
import pandas as pd


class StructuredFinancialQA:

    def __init__(self, csv_path="reports/financial_metrics.csv"):

        self.df = pd.read_csv(csv_path)

    def answer_question(self, question):

        question = question.lower().strip()

        # Step 1: Identify financial metric
        metrics = self.df["metric"].dropna().unique()

        matched_metric = None

        # Match longer metric names first
        sorted_metrics = sorted(
            metrics,
            key=len,
            reverse=True
        )

        for metric in sorted_metrics:

            metric_name = metric.lower()

            if metric_name in question:
                matched_metric = metric
                break

            # Handle alternative wording
            if (
                metric_name == "total revenue from operations"
                and "revenue from operations" in question
            ):
                matched_metric = metric
                break

        if matched_metric is None:
            return None

        # Step 2: Identify financial year
        if "2024" in question:
            year_column = "fy2024"
            financial_year = "FY2024"
        elif "2025" in question:
            year_column = "fy2025"
            financial_year = "FY2025"
        else:
            return "Please specify FY2024 or FY2025."

        # Step 3: Identify statement type
        if "standalone" in question:
            statement_type = "Standalone"

        elif "consolidated" in question:
            statement_type = "Consolidated"

        else:
            statement_type = None

        # Step 4: Filter financial records
        results = self.df[
            self.df["metric"].str.lower()
            == matched_metric.lower()
        ]

        if statement_type:

            results = results[
                results["statement_type"].str.lower()
                == statement_type.lower()
            ]

        if results.empty:
            return "No matching financial record found."

        # Step 5: Generate exact answer
        answers = []

        for _, row in results.iterrows():

            value = row[year_column]

            if pd.isna(value):
                continue

            page = int(row["page"])

            answers.append(
                f"{row['statement_type']} "
                f"{matched_metric} in {financial_year}: "
                f"₹{value:,.2f} crore "
                f"(PDF Page {page})."
            )

        if not answers:
            return "Financial value is unavailable in the dataset."

        return "\n".join(answers)
