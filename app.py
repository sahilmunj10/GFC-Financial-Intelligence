
import streamlit as st
import pandas as pd
import plotly.express as px

from chatbot import load_data
from ai_engine import generate_ai_answer


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="GFC | Financial Intelligence",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# GLASSMORPHISM DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --background: #080d1b;
    --glass: rgba(255,255,255,0.055);
    --glass-border: rgba(255,255,255,0.12);
    --blue: #60a5fa;
    --purple: #a78bfa;
    --cyan: #22d3ee;
    --text: #f1f5f9;
    --muted: #94a3b8;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 5%, rgba(37,99,235,0.18), transparent 35%),
        radial-gradient(ellipse at 90% 20%, rgba(124,58,237,0.16), transparent 35%),
        radial-gradient(ellipse at 50% 100%, rgba(6,182,212,0.10), transparent 40%),
        #080d1b;
    color: var(--text);
}

/* Main content */

.block-container {
    max-width: 1500px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: rgba(12, 20, 39, 0.88);
    border-right: 1px solid rgba(255,255,255,0.09);
    backdrop-filter: blur(22px);
}

[data-testid="stSidebar"] h1 {
    color: #93c5fd;
    font-weight: 800;
}

[data-testid="stSidebar"] p {
    color: #a5b4c8;
}

/* Header */

.brand-label {
    color: #60a5fa;
    letter-spacing: 4px;
    font-size: 11px;
    font-weight: 800;
    margin-bottom: 10px;
}

.main-heading {
    font-size: clamp(30px, 4vw, 43px);
    line-height: 1.2;
    font-weight: 800;
    letter-spacing: -1.8px;
    background: linear-gradient(90deg, #ffffff, #93c5fd, #c4b5fd);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.main-subheading {
    color: #94a3b8;
    font-size: 14px;
    margin-top: 10px;
    margin-bottom: 30px;
}

/* Glass cards */

.glass-card {
    background: linear-gradient(
        135deg,
        rgba(255,255,255,0.095),
        rgba(255,255,255,0.025)
    );
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 18px;
    padding: 22px;
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    box-shadow: 0 12px 35px rgba(0,0,0,0.18);
}

.kpi-card {
    min-height: 132px;
    position: relative;
    overflow: hidden;
}

.kpi-card:after {
    content: "";
    position: absolute;
    width: 100px;
    height: 100px;
    border-radius: 50%;
    background: rgba(96,165,250,0.09);
    filter: blur(30px);
    right: -15px;
    top: -20px;
}

.kpi-label {
    color: #a5b4c8;
    font-size: 13px;
    font-weight: 500;
    margin-bottom: 13px;
}

.kpi-value {
    color: #ffffff;
    font-size: clamp(21px, 2vw, 29px);
    font-weight: 800;
    letter-spacing: -0.8px;
}

.kpi-caption {
    color: #64748b;
    font-size: 11px;
    margin-top: 8px;
}

/* Section headings */

.section-heading {
    font-size: 21px;
    font-weight: 700;
    color: #f8fafc;
    margin-top: 22px;
    margin-bottom: 15px;
}

.section-caption {
    color: #94a3b8;
    font-size: 12px;
    margin-top: -10px;
    margin-bottom: 18px;
}

/* Metrics */

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.11);
    border-radius: 16px;
    padding: 18px;
    backdrop-filter: blur(15px);
}

[data-testid="stMetricLabel"] {
    color: #a5b4c8;
}

[data-testid="stMetricValue"] {
    color: white;
    font-weight: 800;
}

/* Inputs */

div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.13);
    border-radius: 10px;
}

.stTextInput input {
    background: rgba(255,255,255,0.06);
    color: white;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 10px;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(
        110deg,
        rgba(37,99,235,0.24),
        rgba(124,58,237,0.22)
    );
    border: 1px solid rgba(147,197,253,0.25);
    color: #e0f2fe;
    border-radius: 10px;
    font-weight: 600;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: linear-gradient(
        110deg,
        #2563eb,
        #7c3aed
    );
    border-color: #93c5fd;
    color: white;
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(37,99,235,0.2);
}

.stDownloadButton > button {
    background: linear-gradient(110deg, #2563eb, #7c3aed);
    color: white;
    border: none;
    border-radius: 10px;
}

/* Chat messages */

[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 15px;
    padding: 14px;
    margin-bottom: 12px;
    backdrop-filter: blur(12px);
}

/* Chat input */

[data-testid="stChatInput"] {
    border: 1px solid rgba(147,197,253,0.25);
    border-radius: 14px;
    background: rgba(255,255,255,0.06);
}

/* Dataframes */

[data-testid="stDataFrame"] {
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 13px;
    overflow: hidden;
}

/* Divider */

hr {
    border-color: rgba(255,255,255,0.10);
}

/* Footer */

.footer {
    text-align: center;
    color: #64748b;
    font-size: 11px;
    padding: 35px 0 10px 0;
    letter-spacing: 1px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADING
# =========================================================

@st.cache_data
def get_data():

    data = load_data()

    numeric_columns = [
        "Fiscal Year",
        "Total Revenue (USD millions)",
        "Net Income (USD millions)",
        "Total Assets (USD millions)",
        "Total Liabilities (USD millions)",
        "Cash Flow from Operating Activities (USD millions)"
    ]

    for column in numeric_columns:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    return data


try:
    df = get_data()
except Exception as error:
    st.error(f"Dataset loading failed: {error}")
    st.stop()


REVENUE = "Total Revenue (USD millions)"
INCOME = "Net Income (USD millions)"
ASSETS = "Total Assets (USD millions)"
LIABILITIES = "Total Liabilities (USD millions)"
CASH = "Cash Flow from Operating Activities (USD millions)"


# =========================================================
# CHART THEME
# =========================================================

def style_chart(fig, height=370):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter",
            color="#cbd5e1"
        ),
        height=height,
        margin=dict(l=20, r=20, t=55, b=25),
        legend=dict(
            orientation="h",
            y=1.12,
            x=0
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="rgba(255,255,255,0.07)",
        zeroline=False
    )

    return fig


# =========================================================
# REUSABLE KPI CARD
# =========================================================

def kpi_card(label, value, caption):

    st.markdown(f"""
    <div class="glass-card kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-caption">{caption}</div>
    </div>
    """, unsafe_allow_html=True)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("# 💎 GFC")
    st.caption("FINANCIAL INTELLIGENCE")

    st.divider()

    st.markdown("### WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Company Analysis",
            "Compare Companies",
            "AI Financial Chatbot"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### DATASET")

    st.markdown("""
    **Companies**
    - Microsoft
    - Tesla
    - Apple

    **Fiscal Years**

    2023 — 2025

    **Currency**

    USD millions
    """)

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.success("Financial dataset loaded")

    if st.session_state.get("messages"):
        st.info("Chat session active")

    st.caption("GFC Financial Intelligence v3.0")


# =========================================================
# MAIN HEADER
# =========================================================

st.markdown(
    '<div class="brand-label">GLOBAL FINANCE CORP. / ANALYTICS</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-heading">Financial Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subheading">'
    'A unified workspace for financial insights, company analysis and AI-powered intelligence.'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# DASHBOARD
# =========================================================

if page == "Dashboard":

    st.markdown(
        '<div class="section-heading">Financial Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    companies = ["All Companies"] + sorted(
        df["Company"].dropna().unique().tolist()
    )

    years = sorted(
        df["Fiscal Year"].dropna().unique().tolist()
    )

    with col1:
        selected_company = st.selectbox(
            "Select Company",
            companies
        )

    with col2:
        selected_year = st.selectbox(
            "Select Fiscal Year",
            years,
            index=len(years) - 1
        )

    filtered = df[
        df["Fiscal Year"] == selected_year
    ].copy()

    if selected_company != "All Companies":
        filtered = filtered[
            filtered["Company"] == selected_company
        ]

    if filtered.empty:

        st.warning("No financial data available.")

    else:

        revenue = filtered[REVENUE].sum()
        income = filtered[INCOME].sum()
        assets = filtered[ASSETS].sum()
        cash = filtered[CASH].sum()

        st.markdown("### Key Performance Indicators")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            kpi_card(
                "TOTAL REVENUE",
                f"${revenue:,.0f}M",
                f"Fiscal Year {int(selected_year)}"
            )

        with c2:
            kpi_card(
                "NET INCOME",
                f"${income:,.0f}M",
                "Reported earnings"
            )

        with c3:
            kpi_card(
                "TOTAL ASSETS",
                f"${assets:,.0f}M",
                "Financial position"
            )

        with c4:
            kpi_card(
                "OPERATING CASH FLOW",
                f"${cash:,.0f}M",
                "Operating activities"
            )

        st.markdown("---")

        left, right = st.columns(2)

        with left:

            st.markdown("### Revenue Performance")

            fig = px.bar(
                filtered,
                x="Company",
                y=REVENUE,
                color="Company",
                text_auto=".2s"
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        with right:

            st.markdown("### Net Income")

            fig = px.bar(
                filtered,
                x="Company",
                y=INCOME,
                color="Company",
                text_auto=".2s"
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        st.markdown("### Financial Data")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Financial Report",
            data=filtered.to_csv(index=False).encode("utf-8"),
            file_name="GFC_Financial_Report.csv",
            mime="text/csv"
        )


# =========================================================
# COMPANY ANALYSIS
# =========================================================

elif page == "Company Analysis":

    st.markdown("## Company Intelligence")

    company = st.selectbox(
        "Choose Company",
        sorted(df["Company"].dropna().unique())
    )

    data = df[
        df["Company"] == company
    ].sort_values("Fiscal Year").copy()

    data["Revenue Growth (%)"] = (
        data[REVENUE].pct_change() * 100
    )

    data["Net Income Growth (%)"] = (
        data[INCOME].pct_change() * 100
    )

    data["Profit Margin (%)"] = (
        data[INCOME] / data[REVENUE] * 100
    )

    data["Liabilities / Assets (%)"] = (
        data[LIABILITIES] / data[ASSETS] * 100
    )

    latest = data.iloc[-1]

    st.markdown(f"### {company} | FY {int(latest['Fiscal Year'])}")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi_card("REVENUE", f"${latest[REVENUE]:,.0f}M", "Latest fiscal year")

    with c2:
        kpi_card("NET INCOME", f"${latest[INCOME]:,.0f}M", "Latest fiscal year")

    with c3:
        kpi_card("PROFIT MARGIN", f"{latest['Profit Margin (%)']:.2f}%", "Net income / revenue")

    with c4:
        kpi_card("DEBT BURDEN", f"{latest['Liabilities / Assets (%)']:.2f}%", "Liabilities / assets")

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        st.markdown("### Revenue Trend")

        fig = px.line(
            data,
            x="Fiscal Year",
            y=REVENUE,
            markers=True
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:

        st.markdown("### Net Income Trend")

        fig = px.line(
            data,
            x="Fiscal Year",
            y=INCOME,
            markers=True
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.markdown("### Growth Analysis")

    g1, g2 = st.columns(2)

    if pd.notna(latest["Revenue Growth (%)"]):
        g1.metric(
            "Revenue Growth",
            f"{latest['Revenue Growth (%)']:.2f}%"
        )
    else:
        g1.metric("Revenue Growth", "N/A")

    if pd.notna(latest["Net Income Growth (%)"]):
        g2.metric(
            "Net Income Growth",
            f"{latest['Net Income Growth (%)']:.2f}%"
        )
    else:
        g2.metric("Net Income Growth", "N/A")

    st.markdown("### Financial Ratios")

    fig = px.line(
        data,
        x="Fiscal Year",
        y=[
            "Profit Margin (%)",
            "Liabilities / Assets (%)"
        ],
        markers=True
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Company Analysis",
        data=data.to_csv(index=False).encode("utf-8"),
        file_name=f"{company}_Analysis.csv",
        mime="text/csv"
    )


# =========================================================
# COMPARE COMPANIES
# =========================================================

elif page == "Compare Companies":

    st.markdown("## Company Comparison")

    col1, col2 = st.columns(2)

    years = sorted(df["Fiscal Year"].dropna().unique())

    with col1:
        year = st.selectbox(
            "Fiscal Year",
            years,
            key="compare_year"
        )

    metrics = {
        "Revenue": REVENUE,
        "Net Income": INCOME,
        "Total Assets": ASSETS,
        "Total Liabilities": LIABILITIES,
        "Operating Cash Flow": CASH
    }

    with col2:
        selected_metric = st.selectbox(
            "Financial Metric",
            list(metrics.keys())
        )

    metric_column = metrics[selected_metric]

    comparison = df[
        df["Fiscal Year"] == year
    ].copy()

    st.markdown(f"### {selected_metric} | FY {int(year)}")

    fig = px.bar(
        comparison,
        x="Company",
        y=metric_column,
        color="Company",
        text_auto=".2s"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    st.markdown("### Comparison Table")

    st.dataframe(
        comparison[["Company", "Fiscal Year", metric_column]],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Comparison",
        data=comparison.to_csv(index=False).encode("utf-8"),
        file_name="GFC_Company_Comparison.csv",
        mime="text/csv"
    )

    if year > 2023:

        previous = df[
            df["Fiscal Year"] == year - 1
        ][["Company", REVENUE]]

        current = comparison[["Company", REVENUE]]

        merged = current.merge(
            previous,
            on="Company",
            suffixes=("_current", "_previous")
        )

        previous_values = merged[f"{REVENUE}_previous"]

        merged["Revenue Growth (%)"] = (
            (
                merged[f"{REVENUE}_current"]
                - previous_values
            )
            / previous_values.abs().replace(0, pd.NA)
        ) * 100

        st.markdown("### Revenue Growth Comparison")

        growth_fig = px.bar(
            merged,
            x="Company",
            y="Revenue Growth (%)",
            color="Company"
        )

        st.plotly_chart(
            style_chart(growth_fig),
            use_container_width=True
        )


# =========================================================
# HYBRID AI FINANCIAL CHATBOT
# =========================================================

elif page == "AI Financial Chatbot":

    st.markdown("## GFC AI Financial Assistant")

    st.markdown("""
    <div class="glass-card">
        <h3 style="color:#93c5fd;margin-top:0;">
            ✨ Welcome to GFC Intelligence
        </h3>
        <p style="color:#cbd5e1;">
            Ask questions about Microsoft, Tesla and Apple.
            Get financial calculations from Python and
            natural-language explanations from AI.
        </p>
        <span style="color:#34d399;font-size:12px;">
            ● HYBRID FINANCIAL ENGINE
        </span>
    </div>
    """, unsafe_allow_html=True)

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "pending_question" not in st.session_state:
        st.session_state.pending_question = None

    st.markdown("### Try asking")

    examples = [
        "Analyze Microsoft's financial performance in 2025.",
        "Compare Apple and Tesla's revenue in 2025.",
        "Explain Tesla's revenue growth between 2024 and 2025.",
        "What does Apple's profit margin indicate?",
        "Which company had the highest revenue in 2025?"
    ]

    for i in range(0, len(examples), 2):

        cols = st.columns(2)

        for j, col in enumerate(cols):

            index = i + j

            if index < len(examples):

                if col.button(
                    examples[index],
                    key=f"prompt_{index}",
                    use_container_width=True
                ):
                    st.session_state.pending_question = examples[index]

    st.markdown("---")

    st.markdown("### Conversation")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message.get("mode"):
                st.caption(f"Mode: {message['mode']}")

    user_prompt = st.chat_input(
        "Ask GFC about financial performance..."
    )

    prompt = st.session_state.pending_question or user_prompt
    st.session_state.pending_question = None

    if prompt:

        previous_history = st.session_state.messages[-8:]

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner("GFC is analyzing financial data..."):

                response, mode = generate_ai_answer(
                    prompt,
                    df,
                    previous_history
                )

            st.markdown(response)
            st.caption(f"Response mode: {mode}")

        st.session_state.messages.append({
            "role": "assistant",
            "content": response,
            "mode": mode
        })

    if st.session_state.messages:

        if st.button("Clear Conversation"):
            st.session_state.messages = []
            st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    GFC FINANCIAL INTELLIGENCE<br>
    GLOBAL FINANCE CORP. | EDUCATIONAL PROTOTYPE | FY 2023–2025
</div>
""", unsafe_allow_html=True)
