import streamlit as st
import pandas as pd

# ----------------------
# Page Config
# ----------------------
st.set_page_config(
    page_title="Employer Search Portal",
    page_icon="🔎",
    layout="wide"
)

# ----------------------
# Load Data (Backend CSV)
# ----------------------
@st.cache_data
def load_data():
    return pd.read_csv("data.csv")

df = load_data()

# ----------------------
# Custom Styling
# ----------------------
st.markdown("""
    <style>
        .main {
            background-color: #f8f9fa;
        }
        .stTextInput>div>div>input {
            border-radius: 10px;
        }
        .stButton>button {
            border-radius: 10px;
            background-color: #0066cc;
            color: white;
        }
    </style>
""", unsafe_allow_html=True)

# ----------------------
# Header
# ----------------------
st.title("🔎 Employer Search Portal")
st.markdown("Search and analyze employer records instantly.")

# ----------------------
# Sidebar Filters
# ----------------------
st.sidebar.header("Filter Options")

employer_search = st.sidebar.text_input("Search Employer")

status_options = ["All"] + list(df["Account Status"].dropna().unique())
status_filter = st.sidebar.selectbox("Account Status", status_options)

# ----------------------
# Filtering Logic
# ----------------------
filtered_df = df.copy()

if employer_search:
    filtered_df = filtered_df[
        filtered_df["Employer"].str.contains(employer_search, case=False, na=False)
    ]

if status_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Account Status"] == status_filter
    ]

# ----------------------
# Metrics Section
# ----------------------
col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(df))
col2.metric("Filtered Records", len(filtered_df))
col3.metric("Unique Employers", df["Employer"].nunique())

st.divider()

# ----------------------
# Results Table
# ----------------------
st.subheader("Search Results")

st.dataframe(filtered_df, use_container_width=True)

# ----------------------
# Download Button
# ----------------------
csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Filtered Results",
    csv,
    "filtered_results.csv",
    "text/csv"
)

# ----------------------
# Simple Analytics
# ----------------------
st.divider()
st.subheader("Account Status Distribution")

status_counts = df["Account Status"].value_counts()
st.bar_chart(status_counts)