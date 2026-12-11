
import streamlit as st
import pandas as pd
from agents.ai_sql_agent import ask_ai
from agents.insights_agent import generate_insights
from agents.loss_analysis_agent import generate_loss_analysis
from agents.recommendation_agent import generate_recommendations
from agents.report_agent import generate_report
from agents.data_quality_agent import generate_data_quality_report
from agents.data_cleaner import clean_uploaded_dataset
st.set_page_config(
    
    page_title="AI Data Analyst Agent",
    page_icon="📊",
    layout="wide"
)
st.markdown("""
<style>

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: white;
}

[data-testid="stSidebar"] h1 {
    font-size: 25px;
    font-weight: bold;
}

[data-testid="stSidebar"] [data-testid="stSelectbox"] {
    background-color: #1f2937;
}

[data-testid="stMetric"] {
    background-color: #1f2937;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #9ca3af;
}

</style>
""", unsafe_allow_html=True)

st.title("🤖 AI Data Analyst Agent")

st.sidebar.title("🤖 AI Analyst")
st.sidebar.caption("Your Personal BI Assistant")
st.sidebar.divider()

page = st.sidebar.selectbox(
    "Choose an Option",
    [
        "Home",
        "Upload Dataset",
        "Data Cleaning",
        "AI SQL Agent",
        "AI Insights",
        "Loss Analysis",
        "AI Recommendations",
        "Generate Business Report",
        "Data Quality Report"
    ]
)

if "df" not in st.session_state:
    st.session_state.df = None

if page == "Home":

    st.title("🤖 AI Data Analyst Dashboard")

    st.markdown(
        "### Welcome to your Personal AI Business Intelligence Platform"
    )

    st.caption(
        "Upload datasets, analyze business performance, "
        "detect losses and generate AI-powered reports."
    )

    st.divider()

    if st.session_state.df is not None:

        df = st.session_state.df

        st.subheader("📊 Dataset Overview")
        st.subheader("🚀 Quick Actions")

        col1, col2, col3 = st.columns(3)

        with col1:
              st.info("🧠 AI SQL Agent\n\nAsk questions using natural language.")

        with col2:
               st.info("📉 Loss Analysis\n\nFind loss-making products and cities.")

        with col3:
               st.info("📊 AI Insights\n\nUnderstand business performance.")
        

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Rows", f"{len(df):,}")
        col2.metric("Total Columns", f"{len(df.columns):,}")
        col3.metric("Missing Values", f"{df.isnull().sum().sum():,}")

        st.divider()

        st.subheader("📁 Dataset Preview")

        st.dataframe(df.head(10), use_container_width=True)

    else:

        st.info("👋 Please upload a dataset to get started.")

        st.markdown("""
        **Available AI Agents**

        - 📂 Dataset Upload
        - 🧹 Data Cleaning
        - 🧠 AI SQL Agent
        - 📊 Business Insights
        - 📉 Loss Analysis
        - 💡 AI Recommendations
        - 📄 Business Report Generator
        - 🔍 Data Quality Analysis
        """)

elif page == "Upload Dataset":

    st.header("📂 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        try:
            if uploaded_file.name.endswith(".csv"):

                df = pd.read_csv(
                    uploaded_file,
                    encoding="cp1252",
                    encoding_errors="replace"
                )

            else:
                df = pd.read_excel(uploaded_file)

            st.session_state.df = df

            st.success("Dataset Uploaded Successfully!")

            st.subheader("Dataset Preview")
            st.dataframe(df.head(10))

            col1, col2 = st.columns(2)

            col1.metric("Total Rows", df.shape[0])
            col2.metric("Total Columns", df.shape[1])

            st.write("Uploaded File:", uploaded_file.name)

        except Exception as e:
            st.error(f"Upload Error: {e}")


    


elif page == "Data Cleaning":

    st.header("🧹 AI Data Cleaning Agent")

    if st.session_state.df is not None:

        df = st.session_state.df.copy()

        st.subheader("Before Cleaning")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Rows", len(df))
        col2.metric("Missing Values", int(df.isnull().sum().sum()))
        col3.metric("Duplicate Rows", int(df.duplicated().sum()))

        if st.button("Start AI Data Cleaning"):

            with st.spinner("Data Cleaning Agent is working..."):

                try:
                    import os

                    os.makedirs("data/raw", exist_ok=True)

                    raw_path = "data/raw/uploaded_dataset.csv"

                    df.to_csv(raw_path, index=False)

                    (
                        cleaned_df,
                        original_rows,
                        final_rows,
                        output_path
                    ) = clean_uploaded_dataset(raw_path)

                    st.session_state.df = cleaned_df

                    st.success("Data Cleaning Completed Successfully!")

                    col1, col2 = st.columns(2)

                    col1.metric("Original Rows", original_rows)
                    col2.metric("Final Rows", final_rows)

                    st.subheader("Cleaned Dataset Preview")
                    st.dataframe(cleaned_df.head(10))

                    st.write(
                        "Remaining Missing Values:",
                        int(cleaned_df.isnull().sum().sum())
                    )

                    csv = cleaned_df.to_csv(index=False).encode("utf-8")

                    st.download_button(
                        "Download Cleaned Dataset",
                        csv,
                        "Cleaned_Dataset.csv",
                        "text/csv"
                    )

                except Exception as e:
                    st.error(f"Cleaning Error: {e}")

    else:
        st.warning("Please upload a dataset first.")


elif page == "AI SQL Agent":

    st.title("🧠 AI SQL Analyst")
    st.caption("Ask business questions in simple English. AI will generate and execute SQL.")

    st.divider()

    if st.session_state.df is None:
        st.warning("Please upload a dataset first.")

    else:

        st.subheader("💬 Ask Your Business Question")

        st.markdown("**Example questions:**")

        col1, col2 = st.columns(2)

        with col1:
            st.info("Which category has the highest sales?")
            st.info("What is the total profit?")

        with col2:
            st.info("Which city has the highest sales?")
            st.info("Show total sales by category.")

        question = st.text_input(
            "Enter your question",
            placeholder="e.g. Which product generates the highest sales?"
        )

        if st.button("🚀 Generate SQL & Analyze", use_container_width=True):

            if question.strip():

                with st.spinner("AI is generating SQL and analyzing data..."):

                    try:
                        query, columns, results = ask_ai(
                            question,
                            df=st.session_state.df
                        )

                        st.success("SQL Query Generated Successfully!")

                        st.subheader("📝 Generated SQL Query")
                        st.code(query, language="sql")

                        result_df = pd.DataFrame(
                            results,
                            columns=columns
                        )

                        st.subheader("📊 Analysis Results")

                        st.metric("Total Records Found", len(result_df))

                        st.dataframe(
                            result_df,
                            use_container_width=True
                        )

                        st.download_button(
                            "📥 Download Results CSV",
                            result_df.to_csv(index=False).encode("utf-8"),
                            file_name="SQL_Analysis_Results.csv",
                            mime="text/csv"
                        )

                    except Exception as e:
                        st.error(f"SQL Analysis Error: {e}")

            else:
                st.warning("Please enter a business question.")

elif page == "AI Insights":

    st.header("📊 AI Business Insights")

    if st.button("Generate Business Insights"):

        with st.spinner("AI is analyzing business data..."):

            try:
                summary, insights = generate_insights(df=st.session_state.df)

                st.subheader("Business Data Summary")
                st.text(summary)

                st.subheader("AI Business Analysis")
                st.write(insights)

                st.success("AI Insights Generated Successfully!")

            except Exception as e:
                st.error(f"Error: {e}")


elif page == "Loss Analysis":

    st.title("📉 Business Loss Analysis")
    st.caption("Identify loss-making products, categories, cities and discount patterns.")

    st.divider()

    if st.session_state.df is None:
        st.warning("Please upload a dataset first.")

    else:

        if st.button("🚀 Run Loss Analysis", use_container_width=True):

            with st.spinner("Analyzing business losses..."):

                try:

                    (
                        total_records,
                        total_loss,
                        category_loss,
                        city_loss,
                        discount_loss,
                        product_loss
                    ) = generate_loss_analysis(df=st.session_state.df)

                    st.success("Loss Analysis Completed!")

                    st.subheader("📊 Business Loss Overview")

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Loss-Making Records",
                        total_records
                    )

                    col2.metric(
                        "Total Business Loss",
                        f"${total_loss:,.2f}"
                    )

                    st.divider()

                    st.subheader("📁 Category-wise Loss")
                    st.bar_chart(category_loss.abs())

                    st.subheader("🏙️ Top Loss-Making Cities")
                    st.bar_chart(city_loss.abs())

                    st.subheader("🏷️ Discount-wise Loss")
                    st.bar_chart(discount_loss.abs())

                    st.subheader("📦 Top Loss-Making Products")
                    st.dataframe(
                        product_loss.abs(),
                        use_container_width=True
                    )

                except Exception as e:
                    st.error(f"Loss Analysis Error: {e}")


elif page == "AI Recommendations":

    st.title("💡 AI Business Recommendations")

    st.caption(
        "Get AI-powered suggestions to improve business profitability "
        "and reduce losses."
    )

    st.divider()

    if st.session_state.df is None:

        st.warning("Please upload a dataset first.")

    else:

        st.info(
            "AI will analyze your business losses and generate "
            "practical recommendations."
        )

        if st.button(
            "🚀 Generate AI Recommendations",
            use_container_width=True
        ):

            with st.spinner("AI is preparing business recommendations..."):

                try:

                    summary, recommendations = generate_recommendations(
                        df=st.session_state.df
                    )

                    st.success("Recommendations Generated Successfully!")

                    st.subheader("📉 Business Loss Summary")

                    st.text(summary)

                    st.divider()

                    st.subheader("🧠 AI-Powered Recommendations")

                    st.markdown(recommendations)

                    st.download_button(
                        "📥 Download Recommendations",
                        recommendations,
                        file_name="AI_Business_Recommendations.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                except Exception as e:

                    st.error(f"Recommendation Error: {e}")



elif page == "Generate Business Report":

    st.title("📄 AI Business Report Generator")

    st.caption(
        "Generate detailed AI-powered business performance reports "
        "and download them in PDF or TXT format."
    )

    st.divider()

    if st.session_state.df is None:

        st.warning("Please upload a dataset first.")

    else:

        st.info("Your dataset is ready for report generation.")

        if st.button(
            "🚀 Generate Business Report",
            use_container_width=True
        ):

            with st.spinner("AI is preparing your business report..."):

                try:

                    summary, report, pdf_path = generate_report(
                        df=st.session_state.df
                    )

                    st.success("Business Report Generated Successfully!")

                    st.subheader("📊 Business Summary")

                    st.text(summary)

                    st.divider()

                    st.subheader("🧠 AI Business Analysis")

                    st.markdown(report)

                    st.divider()

                    st.subheader("📥 Download Your Reports")

                    col1, col2 = st.columns(2)

                    with col1:

                        with open(pdf_path, "rb") as file:

                            st.download_button(
                                "📄 Download PDF Report",
                                file,
                                file_name="Business_Report.pdf",
                                mime="application/pdf",
                                use_container_width=True
                            )

                    with col2:

                        with open(
                            "reports/business_report.txt", "rb"
                        ) as file:

                            st.download_button(
                                "📝 Download TXT Report",
                                file,
                                file_name="Business_Report.txt",
                                mime="text/plain",
                                use_container_width=True
                            )

                except Exception as e:

                    st.error(f"Report Generation Error: {e}")


elif page == "Data Quality Report":

    st.title("🔍 Data Quality Analyzer")

    st.caption(
        "Check missing values, duplicate records, negative values "
        "and dataset uniqueness."
    )

    st.divider()

    if st.session_state.df is None:

        st.warning("Please upload a dataset first.")

    else:

        if st.button(
            "🚀 Run Data Quality Check",
            use_container_width=True
        ):

            with st.spinner("Analyzing dataset quality..."):

                try:

                    (
                        total_rows,
                        total_columns,
                        missing_values,
                        duplicate_count,
                        negative_values,
                        unique_values
                    ) = generate_data_quality_report(
                        df=st.session_state.df
                    )

                    st.success("Data Quality Check Completed!")

                    st.subheader("📊 Dataset Overview")

                    col1, col2, col3 = st.columns(3)

                    col1.metric("Total Rows", total_rows)
                    col2.metric("Total Columns", total_columns)
                    col3.metric("Duplicate Records", duplicate_count)

                    st.divider()

                    col1, col2 = st.columns(2)

                    with col1:

                        st.subheader("❗ Missing Values")

                        st.dataframe(
                            missing_values.rename("Missing Count"),
                            use_container_width=True
                        )

                    with col2:

                        st.subheader("📉 Negative Values")

                        if negative_values:

                            st.write(negative_values)

                        else:

                            st.success("No negative values found!")

                    st.divider()

                    st.subheader("🔢 Unique Values")

                    st.dataframe(
                        unique_values.rename("Unique Count"),
                        use_container_width=True
                    )

                except Exception as e:

                    st.error(f"Data Quality Error: {e}")
