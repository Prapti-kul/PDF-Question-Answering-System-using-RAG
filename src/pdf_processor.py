
import os
import pymupdf


def extract_pdf_content(file_path, target_pages=None):
    """
    Extract text and tables from a PDF.
    If target_pages is provided, process only those pages.
    Page numbers are 1-based.
    """

    extracted_pages = []

    with pymupdf.open(file_path) as pdf_document:

        total_pages = len(pdf_document)

        if target_pages is None:
            pages_to_process = range(total_pages)
        else:
            pages_to_process = [
                page_number - 1
                for page_number in target_pages
                if 1 <= page_number <= total_pages
            ]

        for page_index in pages_to_process:

            page = pdf_document[page_index]

            page_text = page.get_text("text").strip()

            extracted_tables = []

            try:
                table_finder = page.find_tables()

                for table in table_finder.tables:

                    rows = table.extract()
                    cleaned_rows = []

                    for row in rows:
                        cleaned_row = [
                            str(cell).strip() if cell is not None else ""
                            for cell in row
                        ]

                        if any(cleaned_row):
                            cleaned_rows.append(cleaned_row)

                    if cleaned_rows:
                        extracted_tables.append(cleaned_rows)

            except Exception as error:
                print(
                    f"Warning on page {page_index + 1}: {error}"
                )

            extracted_pages.append({
                "source": os.path.basename(file_path),
                "page": page_index + 1,
                "text": page_text,
                "tables": extracted_tables
            })

    return extracted_pages


def print_extraction_summary(extracted_pages):

    total_tables = sum(
        len(page["tables"]) for page in extracted_pages
    )

    print("\n========== PDF EXTRACTION SUMMARY ==========")
    print(f"Pages processed: {len(extracted_pages)}")
    print(f"Tables detected: {total_tables}")
    print("============================================")


if __name__ == "__main__":

    file_path = "data/bajaj_finance_annual_report.pdf"

    if not os.path.exists(file_path):
        raise FileNotFoundError(file_path)

    target_pages = [226, 228, 368, 370]

    pages = extract_pdf_content(file_path, target_pages)

    print_extraction_summary(pages)
