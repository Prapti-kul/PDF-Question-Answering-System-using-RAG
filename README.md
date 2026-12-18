# Financial Document Intelligence using GenAI

An AI-powered financial document analysis system that extracts financial information from Bajaj Finance Limited's Annual Report 2024–25, performs financial analysis, and answers natural-language questions using Retrieval-Augmented Generation (RAG).

## Project Overview

Financial annual reports contain large amounts of structured and unstructured information. Manually locating financial metrics, comparing yearly performance, and understanding balance sheets can be time-consuming.

This project combines **Python, PDF processing, financial data extraction, FAISS vector search, Llama 3, and Streamlit** to make financial information easier to retrieve, analyze, and understand.

## Key Features

### 1. Financial Dashboard
- View key financial indicators.
- Compare FY2024 and FY2025.
- Switch between standalone and consolidated financial results.
- Visualize financial performance through charts.

### 2. Financial Question Answering
- Ask questions in natural language.
- Retrieve relevant information from financial report content.
- Generate answers using Llama 3.
- Provide source-page references where available.

### 3. Financial Comparison
- Compare financial metrics across two financial years.
- Calculate absolute changes.
- Calculate year-over-year (YoY) growth percentages.
- Visualize financial changes.

### 4. Balance Sheet Analysis
- Extract assets, liabilities, and equity.
- Analyze financial and non-financial assets and liabilities.
- Compare FY2024 and FY2025.
- Validate the accounting equation:

  **Total Assets = Total Liabilities + Total Equity**

### 5. Retrieval-Augmented Generation (RAG)
- Convert PDF content into text chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document embeddings using FAISS.
- Use retrieved context to generate answers with Llama 3 through Ollama.


## Dashboard Screenshots

### 1. Financial Performance Overview
![Overview Dashboard](screenshots/overview.png)

### 2. Financial Question Answering
![Financial Q&A](screenshots/financial_qa.png)

### 3. Financial Comparison
![Financial Comparison](screenshots/financial_comparison.png)

### 4. Balance Sheet Analysis
![Balance Sheet](screenshots/balance_sheet.png)


## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| PDF Processing | PyMuPDF |
| Data Analysis | Pandas, NumPy |
| Embeddings | Sentence Transformers |
| Vector Database | FAISS |
| Generative AI | Llama 3 |
| Local LLM Runtime | Ollama |
| Dashboard | Streamlit |
| Visualization | Streamlit Charts |

## System Architecture

```text
Bajaj Finance Annual Report (PDF)
              |
              v
       PDF Processing
              |
              v
      Text and Table Extraction
              |
              v
     +------------------------+
     |                        |
     v                        v
Financial Metric         Text Chunking
Extraction                    |
     |                        v
     v                  Embeddings
Financial CSVs                |
     |                        v
     v                   FAISS Index
Financial Analysis            |
     |                        v
     |                  Relevant Retrieval
     |                        |
     |                        v
     |                    Llama 3
     |                        |
     +-----------+------------+
                 |
                 v
        Streamlit Dashboard
                 |
                 v
     Financial Insights and Q&A
```

## Project Structure

```text
PDF-Question-Answering-System-using-RAG/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   └── bajaj_finance_annual_report.pdf
│
├── reports/
│   ├── financial_metrics.csv
│   ├── yoy_growth.csv
│   ├── balance_sheet_metrics.csv
│   └── figures/
│
├── vector_store/
│   ├── financial_chunks.pkl
│   └── financial_index.faiss
│
├── src/
│   ├── pdf_processor.py
│   ├── financial_extractor.py
│   ├── financial_analyzer.py
│   ├── rag_pipeline.py
│   ├── structured_financial_qa.py
│   ├── financial_qa_system.py
│   ├── financial_comparison.py
│   ├── balance_sheet_extractor.py
│   └── balance_sheet_analyzer.py
│
└── tests/
```

## Financial Analysis Results

Selected extracted consolidated financial metrics (₹ crore):

| Metric | FY2024 | FY2025 |
|---|---:|---:|
| Loans | 326,293.32 | 407,844.14 |
| Total Assets | 375,741.62 | 466,126.83 |
| Interest Income | 48,306.60 | 61,163.55 |
| Revenue from Operations | 54,973.89 | 69,683.51 |
| Profit After Tax | 14,451.17 | 16,779.48 |

The system also calculates year-over-year growth and validates the balance sheet for both financial years.

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Ollama
- Llama 3 model

### 1. Clone the repository

```powershell
git clone https://github.com/Prapti-kul/PDF-Question-Answering-System-using-RAG.git

cd PDF-Question-Answering-System-using-RAG
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Set up Ollama

Install Ollama and download the Llama 3 model:

```powershell
ollama pull llama3
```

Ensure the Ollama service is running.

### 5. Run the Streamlit application

```powershell
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## Testing

The following dashboard modules were manually tested:

| Module | Status |
|---|---|
| Overview Dashboard | Passed |
| Financial Question Answering | Passed |
| Financial Comparison | Passed |
| Balance Sheet Analysis | Passed |

Backend modules were also tested for financial extraction, structured question answering, RAG retrieval, financial comparisons, and balance sheet validation.

## Skills Demonstrated

- Python programming
- Data extraction and preprocessing
- PDF document processing
- Financial data analysis
- Natural Language Processing
- Retrieval-Augmented Generation (RAG)
- Vector similarity search
- Large Language Models
- Prompt engineering
- Streamlit dashboard development

## Limitations

- The project currently analyzes a specific annual report rather than arbitrary financial documents.
- LLM-generated explanations may contain inaccuracies and should be checked against the original report.
- Extracted financial figures depend on the correctness of PDF parsing and extraction rules.
- This is an educational portfolio project, not a production financial decision-making system.

## Future Improvements

- Support multiple companies and annual reports.
- Add financial ratio analysis.
- Implement automated document ingestion.
- Improve answer verification and source citations.
- Add interactive company-to-company comparisons.
- Deploy the application to a cloud platform.

## Author

**Prapti Kulkarni**

Aspiring Data Scientist | Python | SQL | Machine Learning | GenAI

GitHub: https://github.com/Prapti-kul

---

*This project was developed for learning and portfolio demonstration using publicly available financial-report information.*