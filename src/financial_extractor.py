
import pandas as pd


FINANCIAL_METRICS = [
    "Interest income",
    "Total revenue from operations",
    "Total expenses",
    "Profit before tax",
    "Profit after tax",
    "Total assets",
    "Total liabilities",
    "Loans"
]


def clean_numeric_value(value):
    """Convert financial text values into numeric values."""

    if value is None:
        return None

    value = str(value).strip()

    if not value or value in ["-", "—", "None"]:
        return None

    value = value.replace(",", "")

    try:
        return float(value)
    except ValueError:
        return None


def extract_financial_tables(extracted_pages):
    """Extract structured tables while preserving source and page."""

    financial_tables = []

    for page in extracted_pages:

        for table in page["tables"]:

            if not table or len(table) < 2:
                continue

            df = pd.DataFrame(table)

            financial_tables.append({
                "source": page["source"],
                "page": page["page"],
                "table": df
            })

    return financial_tables


def extract_financial_metrics(financial_tables):
    """Identify important financial metrics in extracted tables."""

    extracted_metrics = []

    for item in financial_tables:

        df = item["table"]

        # Identify statement type
        if item["page"] in [226, 228]:
            statement_type = "Standalone"

        elif item["page"] in [368, 370]:
            statement_type = "Consolidated"

        else:
            statement_type = "Unknown"

        for _, row in df.iterrows():

            row_values = [
                str(value).strip()
                if value is not None else ""
                for value in row
            ]

            metric_name = row_values[0]

            for metric in FINANCIAL_METRICS:

                if metric_name.lower() != metric.lower():
                    continue

                # Extract note number
                note_number = (
                    row_values[1]
                    if len(row_values) > 1 else ""
                )

                # Extract FY2025 and FY2024 values
                numeric_values = [
                    clean_numeric_value(value)
                    for value in row_values[2:]
                ]

                numeric_values = [
                    value for value in numeric_values
                    if value is not None
                ]

                fy2025 = (
                    numeric_values[0]
                    if len(numeric_values) > 0 else None
                )

                fy2024 = (
                    numeric_values[1]
                    if len(numeric_values) > 1 else None
                )

                extracted_metrics.append({
                    "metric": metric,
                    "note_number": note_number,
                    "fy2025": fy2025,
                    "fy2024": fy2024,
                    "statement_type": statement_type,
                    "source": item["source"],
                    "page": item["page"]
                })

    return extracted_metrics


def calculate_yoy_growth(metrics):
    """Calculate year-over-year growth percentage."""

    growth_results = []

    print("\n========== YEAR-OVER-YEAR GROWTH ==========")

    for item in metrics:

        fy2025 = item["fy2025"]
        fy2024 = item["fy2024"]

        if (
            fy2025 is None
            or fy2024 is None
            or fy2024 == 0
        ):
            continue

        growth = ((fy2025 - fy2024) / fy2024) * 100

        result = {
            "metric": item["metric"],
            "statement_type": item["statement_type"],
            "fy2025": fy2025,
            "fy2024": fy2024,
            "yoy_growth_percent": round(growth, 2),
            "source": item["source"],
            "page": item["page"]
        }

        growth_results.append(result)

        print(
            f"{item['statement_type']} | "
            f"{item['metric']}: {growth:.2f}%"
        )

    print("============================================")

    return growth_results


def print_financial_metrics(metrics):
    """Display extracted financial metrics."""

    print("\n========== STRUCTURED FINANCIAL METRICS ==========")

    for item in metrics:

        print(f"\nMetric: {item['metric']}")
        print(f"Note Number: {item['note_number']}")
        print(f"FY2025: {item['fy2025']}")
        print(f"FY2024: {item['fy2024']}")
        print(f"Statement: {item['statement_type']}")
        print(f"PDF Page: {item['page']}")

    print("\n===================================================")
