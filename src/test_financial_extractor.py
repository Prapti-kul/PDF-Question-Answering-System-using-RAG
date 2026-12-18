
import os
import pandas as pd

from src.pdf_processor import extract_pdf_content

from src.financial_extractor import (
    extract_financial_tables,
    extract_financial_metrics,
    print_financial_metrics,
    calculate_yoy_growth
)


def main():

    pdf_path = "data/bajaj_finance_annual_report.pdf"

    # Create reports directory
    os.makedirs("reports", exist_ok=True)

    # Financial statement pages
    target_pages = [226, 228, 368, 370]

    # Step 1: Extract PDF content
    pages = extract_pdf_content(pdf_path, target_pages)

    # Step 2: Extract financial tables
    financial_tables = extract_financial_tables(pages)

    # Step 3: Extract financial metrics
    metrics = extract_financial_metrics(financial_tables)

    # Step 4: Display financial metrics
    print_financial_metrics(metrics)

    # Step 5: Calculate YoY growth
    growth_results = calculate_yoy_growth(metrics)

    # Step 6: Save financial metrics to CSV
    metrics_df = pd.DataFrame(metrics)

    metrics_path = "reports/financial_metrics.csv"

    metrics_df.to_csv(metrics_path, index=False)

    print(f"\nFinancial metrics saved: {metrics_path}")

    # Step 7: Save YoY results to CSV
    growth_df = pd.DataFrame(growth_results)

    growth_path = "reports/yoy_growth.csv"

    growth_df.to_csv(growth_path, index=False)

    print(f"YoY growth results saved: {growth_path}")

    print("\n========== EXPORT SUMMARY ==========")
    print(f"Financial metric records: {len(metrics_df)}")
    print(f"YoY growth records: {len(growth_df)}")
    print("CSV export completed successfully!")
    print("====================================")


if __name__ == "__main__":
    main()
