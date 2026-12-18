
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
                f"CSV not found: {self.csv_path}. "
                "Run the balance sheet extractor first."
            )

        self.data = pd.read_csv(self.csv_path)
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
            raise ValueError("Use fy2025 or fy2024.")

        return self.data[["metric", year, "page"]].copy()

    def calculate_change(self, metric):
        row = self.get_metric(metric)

        if row is None:
            return None

        fy2025 = float(row["fy2025"])
        fy2024 = float(row["fy2024"])

        growth = None if fy2024 == 0 else round(
            ((fy2025 - fy2024) / fy2024) * 100, 2
        )

        return {
            "metric": metric,
            "fy2024": fy2024,
            "fy2025": fy2025,
            "absolute_change": round(fy2025 - fy2024, 2),
            "yoy_growth_percent": growth,
            "page": int(row["page"])
        }

    def validate_balance_sheet(self, year="fy2025"):
        if year not in ["fy2025", "fy2024"]:
            raise ValueError("Use fy2025 or fy2024.")

        assets = self.get_metric("Total assets")
        liabilities = self.get_metric("Total liabilities")
        equity = self.get_metric("Total Equity")
        reported = self.get_metric("Total liabilities and equity")

        if any(x is None for x in [assets, liabilities, equity, reported]):
            return {"year": year, "balanced": False,
                    "error": "Required metrics are missing."}

        total_assets = float(assets[year])
        total_liabilities = float(liabilities[year])
        total_equity = float(equity[year])
        reported_total = float(reported[year])

        calculated_total = round(total_liabilities + total_equity, 2)
        difference = round(total_assets - calculated_total, 2)

        return {
            "year": year,
            "total_assets": total_assets,
            "total_liabilities": total_liabilities,
            "total_equity": total_equity,
            "calculated_liabilities_and_equity": calculated_total,
            "reported_liabilities_and_equity": reported_total,
            "difference": difference,
            "balanced": difference == 0 and calculated_total == reported_total
        }

    def generate_summary(self, year="fy2025"):
        validation = self.validate_balance_sheet(year)

        if "error" in validation:
            return validation["error"]

        lines = [
            f"CONSOLIDATED BALANCE SHEET SUMMARY - {year.upper()}",
            "",
        ]

        for metric in [
            "Financial assets",
            "Non-financial assets",
            "Total assets",
            "Financial liabilities",
            "Non-financial liabilities",
            "Total liabilities",
            "Total Equity"
        ]:
            row = self.get_metric(metric)

            if row is not None:
                lines.append(
                    f"{metric}: Rs. {float(row[year]):,.2f} crore"
                )

        lines.extend([
            "",
            f"Balanced: {validation['balanced']}",
            f"Difference: Rs. {validation['difference']:,.2f} crore"
        ])

        return "\n".join(lines)

    def answer_question(self, question):
        q = question.lower()

        year = "fy2024" if "2024" in q else "fy2025"

        if (
            "balance sheet" in q
            and any(word in q for word in ["explain", "summary", "overview"])
        ):
            return self.generate_summary(year)

        if "balanced" in q or "validation" in q:
            result = self.validate_balance_sheet(year)

            if "error" in result:
                return result["error"]

            return (
                f"{year.upper()} balance sheet balanced: "
                f"{result['balanced']}. "
                f"Difference: Rs. {result['difference']:,.2f} crore."
            )

        aliases = {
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
            "borrowings": "Borrowings (other than debt securities)"
        }

        for alias in sorted(aliases, key=len, reverse=True):
            if alias in q:
                metric = aliases[alias]
                row = self.get_metric(metric)

                if row is None:
                    return f"Metric not found: {metric}"

                return (
                    f"{metric} for {year.upper()} is "
                    f"Rs. {float(row[year]):,.2f} crore. "
                    f"Source: Annual Report, PDF page {int(row['page'])}."
                )

        return "Metric not identified. Please specify a balance sheet metric."


if __name__ == "__main__":
    analyzer = BalanceSheetAnalyzer()
    print(analyzer.generate_summary("fy2025"))
