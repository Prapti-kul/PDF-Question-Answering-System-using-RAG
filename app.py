
import streamlit as st
import pandas as pd
from pathlib import Path

from src.financial_qa_system import FinancialQASystem
from src.balance_sheet_analyzer import BalanceSheetAnalyzer


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Bajaj Finance | Financial Intelligence",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

FINANCIAL_CSV = BASE_DIR / "reports" / "financial_metrics.csv"
BALANCE_SHEET_CSV = BASE_DIR / "reports" / "balance_sheet_metrics.csv"


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_financial_data():
    return pd.read_csv(FINANCIAL_CSV)


@st.cache_data
def load_balance_sheet_data():
    return pd.read_csv(BALANCE_SHEET_CSV)


@st.cache_resource
def load_qa_system():
    return FinancialQASystem()


@st.cache_resource
def load_balance_analyzer():
    return BalanceSheetAnalyzer(str(BALANCE_SHEET_CSV))


try:
    financial_df = load_financial_data()
    balance_df = load_balance_sheet_data()

except Exception as error:
    st.error(f"Unable to load financial data: {error}")
    st.stop()


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_metric(metric, statement_type, year):

    result = financial_df[
        (financial_df["metric"].str.lower() == metric.lower())
        & (
            financial_df["statement_type"].str.lower()
            == statement_type.lower()
        )
    ]

    if result.empty:
        return None

    return float(result.iloc[0][year])


def get_metric_page(metric, statement_type):

    result = financial_df[
        (financial_df["metric"].str.lower() == metric.lower())
        & (
            financial_df["statement_type"].str.lower()
            == statement_type.lower()
        )
    ]

    if result.empty:
        return None

    return int(result.iloc[0]["page"])


def format_crore(value):

    if value is None:
        return "N/A"

    return f"₹{value:,.2f} Cr"


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📊 Bajaj Finance")
st.subheader("Financial Document Intelligence")

st.markdown(
    """
    An AI-powered financial analysis platform built using
    **Python, FAISS, Sentence Transformers, Llama 3 and Streamlit**.

    Analyze annual report data, compare financial performance,
    validate balance sheets and ask questions using RAG.
    """
)

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("Financial Intelligence")

    st.markdown("### Company Information")

    st.write("**Company:** Bajaj Finance Limited")
    st.write("**Annual Report:** 2024–25")
    st.write("**Currency:** Indian Rupees")
    st.write("**Unit:** Crore")

    st.divider()

    st.markdown("### Technologies")

    st.write(
        """
        - Python
        - Pandas
        - Streamlit
        - FAISS
        - Sentence Transformers
        - Llama 3
        - Ollama
        """
    )

    st.divider()

    if st.button("Clear Chat History", use_container_width=True):

        st.session_state.messages = []
        st.session_state.pending_question = ""
        st.rerun()


# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------

overview_tab, qa_tab, comparison_tab, balance_tab = st.tabs(
    [
        "📈 Overview",
        "💬 Financial Q&A",
        "📊 Financial Comparison",
        "⚖️ Balance Sheet"
    ]
)


# ==================================================
# TAB 1: OVERVIEW
# ==================================================

with overview_tab:

    st.header("Financial Performance Overview")

    statement_type = st.selectbox(
        "Select Statement Type",
        ["Consolidated", "Standalone"],
        key="overview_statement"
    )

    year = st.selectbox(
        "Select Financial Year",
        ["fy2025", "fy2024"],
        format_func=lambda x: x.upper(),
        key="overview_year"
    )

    st.caption(
        f"Showing {statement_type} financial results for {year.upper()}."
    )

    total_assets = get_metric(
        "Total assets", statement_type, year
    )

    loans = get_metric(
        "Loans", statement_type, year
    )

    revenue = get_metric(
        "Total revenue from operations", statement_type, year
    )

    profit = get_metric(
        "Profit after tax", statement_type, year
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Assets",
        format_crore(total_assets)
    )

    col2.metric(
        "Loans",
        format_crore(loans)
    )

    col3.metric(
        "Revenue from Operations",
        format_crore(revenue)
    )

    col4.metric(
        "Profit After Tax",
        format_crore(profit)
    )

    st.divider()

    st.subheader("Financial Metrics")

    overview_metrics = [
        "Loans",
        "Total assets",
        "Interest income",
        "Total revenue from operations",
        "Total expenses",
        "Profit before tax",
        "Profit after tax"
    ]

    overview_rows = []

    for metric in overview_metrics:

        value = get_metric(metric, statement_type, year)

        if value is not None:

            overview_rows.append({
                "Metric": metric,
                "Amount (₹ Crore)": value,
                "PDF Page": get_metric_page(
                    metric, statement_type
                )
            })

    overview_table = pd.DataFrame(overview_rows)

    st.dataframe(
        overview_table,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Financial Performance: FY2024 vs FY2025")

    chart_data = []

    for metric in overview_metrics:

        fy2024 = get_metric(
            metric, statement_type, "fy2024"
        )

        fy2025 = get_metric(
            metric, statement_type, "fy2025"
        )

        if fy2024 is not None and fy2025 is not None:

            chart_data.append({
                "Metric": metric,
                "FY2024": fy2024,
                "FY2025": fy2025
            })

    if chart_data:

        chart_df = pd.DataFrame(chart_data).set_index("Metric")

        st.bar_chart(chart_df)

    st.caption(
        "Source: Bajaj Finance Limited Annual Report 2024–25."
    )


# ==================================================
# TAB 2: FINANCIAL QUESTION ANSWERING
# ==================================================

with qa_tab:

    st.header("Financial Question Answering")

    st.write(
        "Ask questions about financial metrics, annual report "
        "details, year-over-year growth and balance sheet information."
    )

    example_questions = [
        "What were the consolidated total assets in FY2025?",
        "What was the standalone profit after tax in FY2025?",
        "What was the consolidated revenue from operations growth?",
        "Explain the consolidated balance sheet of Bajaj Finance."
    ]

    selected_example = st.selectbox(
        "Choose an example question",
        ["Select a question"] + example_questions,
        key="example_question"
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "pending_question" not in st.session_state:
        st.session_state.pending_question = ""

    if st.button("Ask Example Question"):

        if selected_example != "Select a question":
            st.session_state.pending_question = selected_example

    # Display chat history

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input

    user_question = st.chat_input(
        "Ask a financial question..."
    )

    if st.session_state.pending_question:

        question = st.session_state.pending_question
        st.session_state.pending_question = ""

    else:

        question = user_question

    # Process question

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:

                with st.spinner(
                    "Analyzing the annual report..."
                ):

                    qa_system = load_qa_system()

                    answer = qa_system.ask(question)

                st.markdown(answer)

            except Exception as error:

                answer = f"An error occurred: {error}"

                st.error(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })


# ==================================================
# TAB 3: FINANCIAL COMPARISON
# ==================================================

with comparison_tab:

    st.header("Financial Year Comparison")

    st.write(
        "Compare Bajaj Finance's financial performance "
        "between FY2024 and FY2025."
    )

    comparison_statement = st.selectbox(
        "Statement Type",
        ["Consolidated", "Standalone"],
        key="comparison_statement"
    )

    available_metrics = [
        "Loans",
        "Total assets",
        "Interest income",
        "Total revenue from operations",
        "Total expenses",
        "Profit before tax",
        "Profit after tax"
    ]

    selected_metric = st.selectbox(
        "Select Financial Metric",
        available_metrics
    )

    fy2024_value = get_metric(
        selected_metric,
        comparison_statement,
        "fy2024"
    )

    fy2025_value = get_metric(
        selected_metric,
        comparison_statement,
        "fy2025"
    )

    if fy2024_value is not None and fy2025_value is not None:

        absolute_change = fy2025_value - fy2024_value

        if fy2024_value != 0:

            growth = (
                absolute_change / fy2024_value
            ) * 100

        else:

            growth = None

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "FY2024",
            format_crore(fy2024_value)
        )

        col2.metric(
            "FY2025",
            format_crore(fy2025_value)
        )

        col3.metric(
            "Absolute Change",
            format_crore(absolute_change)
        )

        if growth is not None:

            st.metric(
                "Year-over-Year Growth",
                f"{growth:.2f}%"
            )

        else:

            st.metric(
                "Year-over-Year Growth",
                "N/A"
            )

        comparison_chart = pd.DataFrame(
            {
                "Amount (₹ Crore)": [
                    fy2024_value,
                    fy2025_value
                ]
            },
            index=["FY2024", "FY2025"]
        )

        st.subheader("Comparison Chart")

        st.bar_chart(comparison_chart)

        st.caption(
            "Source pages: FY2024 and FY2025 financial statements "
            "in the annual report."
        )

    else:

        st.warning("Financial data not available for this metric.")


# ==================================================
# TAB 4: BALANCE SHEET
# ==================================================

with balance_tab:

    st.header("Balance Sheet Analysis")

    st.write(
        "Analyze consolidated assets, liabilities and equity "
        "and validate the accounting equation."
    )

    balance_year = st.selectbox(
        "Select Financial Year",
        ["fy2025", "fy2024"],
        format_func=lambda x: x.upper(),
        key="balance_year"
    )

    try:

        balance_analyzer = load_balance_analyzer()

        validation = balance_analyzer.validate_balance_sheet(
            balance_year
        )

        if "error" not in validation:

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Assets",
                format_crore(validation["total_assets"])
            )

            col2.metric(
                "Total Liabilities",
                format_crore(validation["total_liabilities"])
            )

            col3.metric(
                "Total Equity",
                format_crore(validation["total_equity"])
            )

            st.divider()

            st.subheader("Balance Sheet Validation")

            if validation["balanced"]:

                st.success(
                    "Balance sheet is balanced. "
                    "Assets = Liabilities + Equity."
                )

            else:

                st.error(
                    "Balance sheet validation failed. "
                    "Please investigate the difference."
                )

            st.metric(
                "Difference",
                format_crore(validation["difference"])
            )

            st.write(
                "**Calculated Liabilities + Equity:** ",
                format_crore(
                    validation[
                        "calculated_liabilities_and_equity"
                    ]
                )
            )

            st.write(
                "**Reported Liabilities + Equity:** ",
                format_crore(
                    validation[
                        "reported_liabilities_and_equity"
                    ]
                )
            )

            st.divider()

            st.subheader("Detailed Balance Sheet Metrics")

            detailed_balance = balance_analyzer.get_balance_sheet(
                balance_year
            )

            st.dataframe(
                detailed_balance,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("Assets vs Liabilities and Equity")

            chart_df = pd.DataFrame(
                {
                    "Amount (₹ Crore)": [
                        validation["total_assets"],
                        validation["total_liabilities"],
                        validation["total_equity"]
                    ]
                },
                index=[
                    "Total Assets",
                    "Total Liabilities",
                    "Total Equity"
                ]
            )

            st.bar_chart(chart_df)

        else:

            st.error(validation["error"])

    except Exception as error:

        st.error(
            f"Unable to load balance sheet analysis: {error}"
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "Financial Document Intelligence | "
    "Bajaj Finance Annual Report 2024–25 | "
    "Built with Python, Streamlit, FAISS and Llama 3"
)
