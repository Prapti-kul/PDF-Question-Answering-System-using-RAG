
import pandas as pd


class FinancialComparison:

    def __init__(self, csv_path="reports/yoy_growth.csv"):

        self.df = pd.read_csv(csv_path)

    def answer_question(self, question):

        question = question.lower().strip()

        # Step 1: Identify financial metric
        metrics = self.df["metric"].dropna().unique()

        matched_metric = None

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

            if (
                metric_name == "total revenue from operations"
                and "revenue from operations" in question
            ):
                matched_metric = metric
                break

        if matched_metric is None:
            return None

        # Step 2: Identify statement type
        if "standalone" in question:
            statement_type = "Standalone"

        elif "consolidated" in question:
            statement_type = "Consolidated"

        else:
            return "Please specify standalone or consolidated."

        # Step 3: Retrieve matching record
        results = self.df[
            (self.df["metric"].str.lower() == matched_metric.lower())
            &
            (self.df["statement_type"].str.lower() == statement_type.lower())
        ]

        if results.empty:
            return "No matching financial comparison found."

        row = results.iloc[0]

        fy2025 = float(row["fy2025"])
        fy2024 = float(row["fy2024"])
        growth = float(row["yoy_growth_percent"])

        # Step 4: Calculate absolute change
        absolute_change = fy2025 - fy2024

        # Step 5: Generate comparison
        return (
            f"{statement_type} {matched_metric} comparison:\n"
            f"FY2024: ₹{fy2024:,.2f} crore\n"
            f"FY2025: ₹{fy2025:,.2f} crore\n"
            f"Absolute change: ₹{absolute_change:,.2f} crore\n"
            f"YoY growth: {growth:.2f}%\n"
            f"Source: PDF Page {int(row['page'])}."
        )
