
import os
import pandas as pd


CSV_PATH = "reports/balance_sheet_metrics.csv"


class BalanceSheetAnalyzer:

    def __init__(self, csv_path=CSV_PATH):

        self.csv_path = csv_path
        self.data = None

        self.load_data()

    def load_data(self):

        if not os.path.exists(self.csv_path):
            raise FileNotFoundError(
                f"Balance sheet CSV not found: {self.csv_path}. "
                "Run python -m src.balance_sheet_extractor first."
            )

        self.data = pd.read_csv(self.csv_path)

        required_columns = [
            "metric",
            "fy2025",
            "fy2024",
            "page"
        ]

        missing = [
            column for column in required_columns
            if column not in self.data.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required CSV columns: {missing}"
            )

        self.data["metric"] = self.data["metric"].astype(str).str.strip()

        print("Balance sheet data loaded successfully.")

    def get_metric(self, metric):

        result = self.data[
            self.data["metric"].str.lower() == metric.lower()
        ]

        if result.empty:
            return None

        return result.iloc[0]

    def get_balance_sheet(self, year="fy2025"):

        if year not in ["fy2025", "fy2024"]:
            raise ValueError(
                "Year must be 'fy2025' or 'fy2024'."
            )

        return self.data[
            ["metric", year, "page"]
        ].sort_values("metric").reset_index(drop=True)

    def calculate_change(self, metric):

        row = self.get_metric(metric)

        if row is None:
            return None

        fy2025 = float(row["fy2025"])
        fy2024 = float(row["fy2024"])

        absolute_change = round(fy2025 - fy2024, 2)

        if fy2024 == 0:
            growth = None
        else:
            growth = round(
                (absolute_change / fy2024) * 100,
                2
            )

        return {
            "metric": metric,
            "fy2024": fy2024,
            "fy2025": fy2025,
            "absolute_change": absolute_change,
            "yoy_growth_percent": growth,
            "page": int(row["page"])
        }

    def validate_balance_sheet(self, year="fy2025"):

        if year not in ["fy2025", "fy2024"]:
            raise ValueError(
                "Year must be 'fy2025' or 'fy2024'."
            )

        assets = self.get_metric("Total assets")
        liabilities = self.get_metric("Total liabilities")
        equity = self.get_metric("Total Equity")
        reported_total = self.get_metric(
            "Total liabilities and equity"
        )

        if any(
            item is None
            for item in [assets, liabilities, equity, reported_total]
        ):
            return {
                "year": year,
                "balanced": False,
                "error": "Required balance sheet metrics are missing."
            }

        total_assets = float(assets[year])
        total_liabilities = float(liabilities[year])
        total_equity = float(equity[year])
        reported = float(reported_total[year])

        calculated_total = round(
            total_liabilities + total_equity,
            2
        )

        difference = round(
            total_assets - calculated_total,
            2
        )

        return {
            "year": year,
            "total_assets": total_assets,
            "total_liabilities": total_liabilities,
            "total_equity": total_equity,
            "calculated_liabilities_and_equity": calculated_total,
            "reported_liabilities_and_equity": reported,
            "difference": difference,
            "balanced": difference == 0 and calculated_total == reported
        }

    def generate_summary(self, year="fy2025"):

        validation = self.validate_balance_sheet(year)

        if "error" in validation:
            return validation["error"]

        assets = validation["total_assets"]
        liabilities = validation["total_liabilities"]
        equity = validation["total_equity"]

        financial_assets = self.get_metric("Financial assets")
        non_financial_assets = self.get_metric("Non-financial assets")

        financial_liabilities = self.get_metric("Financial liabilities")
        non_financial_liabilities = self.get_metric(
            "Non-financial liabilities"
        )

        summary = [
            f"CONSOLIDATED BALANCE SHEET SUMMARY - {year.upper()}",
            "",
            f"Total assets: Rs. {assets:,.2f} crore",
            f"Financial assets: Rs. {float(financial_assets[year]):,.2f} crore",
            f"Non-financial assets: Rs. {float(non_financial_assets[year]):,.2f} crore",
            "",
            f"Total liabilities: Rs. {liabilities:,.2f} crore",
            f"Financial liabilities: Rs. {float(financial_liabilities[year]):,.2f} crore",
            f"Non-financial liabilities: Rs. {float(non_financial_liabilities[year]):,.2f} crore",
            "",
            f"Total equity: Rs. {equity:,.2f} crore",
            "",
            f"Balance sheet balanced: {validation['balanced']}",
            f"Validation difference: Rs. {validation['difference']:,.2f} crore"
        ]

        return "\n".join(summary)

    def answer_question(self, question):

        question_lower = question.lower()

        year = (
            "fy2024"
            if "2024" in question_lower
            else "fy2025"
        )

        metric_aliases = {
            "total assets": "Total assets",
            "financial assets": "Financial assets",
            "non-financial assets": "Non-financial assets",
            "total liabilities": "Total liabilities",
            "financial liabilities": "Financial liabilities",
            "non-financial liabilities": "Non-financial liabilities",
            "total equity": "Total Equity",
            "equity": "Total Equity",
            "debt securities": "Debt securities",
            "deposits": "Deposits",
            "subordinated liabilities": "Subordinated liabilities",
            "other financial liabilities": "Other financial liabilities",
            "provisions": "Provisions",
            "borrowings": "Borrowings (other than debt securities)",
            "loans": "Loans"
        }

        if "balance sheet" in question_lower and (
            "explain" in question_lower
            or "summary" in question_lower
            or "overview" in question_lower
        ):
            return self.generate_summary(year)

        if "balanced" in question_lower or "balance validation" in question_lower:
            validation = self.validate_balance_sheet(year)

            if "error" in validation:
                return validation["error"]

            return (
                f"{year.upper()} balance sheet balanced: "
                f"{validation['balanced']}. "
                f"Difference: Rs. {validation['difference']:,.2f} crore."
            )

        for alias in sorted(
            metric_aliases,
            key=len,
            reverse=True
        ):

            if alias in question_lower:

                metric = metric_aliases[alias]
                row = self.get_metric(metric)

                if row is None:
                    return f"Metric not found: {metric}"

                value = float(row[year])

                return (
                    f"{metric} for {year.upper()} is "
                    f"Rs. {value:,.2f} crore. "
                    f"Source: Annual Report, PDF page {int(row['page'])}."
                )

        return (
            "I could not identify the requested balance sheet metric. "
            "Try asking about total assets, total liabilities, "
            "financial assets, non-financial assets, or total equity."
        )
