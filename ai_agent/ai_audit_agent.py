
import plotly.express as px
import streamlit as st
import pandas as pd
import textwrap
from io import BytesIO

from audit_engine import (
    load_data,
    get_summary,
    get_fraud_counts,
    get_employee_analysis,
    get_branch_analysis,
    get_payment_analysis
)

from gemini_agent import ask_audit_agent


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AUDITIQ | AI Audit Intelligence",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. HTML RENDERING HELPER
# ==========================================

def render_html(content):
    st.html(textwrap.dedent(content).strip())


def render_svg(content):
    st.components.v1.html(
        textwrap.dedent(content).strip(),
        height=310,
        scrolling=False
    )


# ==========================================
# 3. CUSTOM CSS
# ==========================================

render_html("""
<style>

.stApp {
    background: #101113;
    color: #E5E7EB;
}

[data-testid="stSidebar"] {
    background: #17181B;
    border-right: 1px solid #303236;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 2rem;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #F5F5F5 !important;
    letter-spacing: -0.5px;
}

p, label {
    color: #B8B9BD;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #292B2F, #191A1D);
    border: 1px solid #383A3F;
    padding: 22px;
    border-radius: 15px;
    box-shadow: 5px 5px 12px #08090A,
                -3px -3px 10px #25272B;
}

div[data-testid="stMetricLabel"] {
    color: #A1A1AA;
}

div[data-testid="stMetricValue"] {
    color: #F5F5F5;
    font-weight: 700;
}

.stButton > button {
    border-radius: 10px;
    background: #292B2F;
    color: #E5E7EB;
    border: 1px solid #414348;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #414348;
    color: white;
    border-color: #777B83;
}

.stDownloadButton > button {
    background: #D4D4D8;
    color: #111113;
    border-radius: 10px;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background: #FFFFFF;
    color: #111113;
}

[data-testid="stDataFrame"] {
    border: 1px solid #383A3F;
    border-radius: 12px;
    overflow: hidden;
}

[data-testid="stChatMessage"] {
    background: #1C1E21;
    border: 1px solid #34363B;
    border-radius: 15px;
    padding: 12px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border: 1px solid #55585E;
    border-radius: 15px;
}

hr {
    border-color: #34363B;
}

.small-muted {
    color: #92949A;
    font-size: 13px;
}

.hero-card {
    background: linear-gradient(115deg, #292B2F, #151619);
    border: 1px solid #3B3D42;
    border-radius: 20px;
    padding: 30px;
    box-shadow: 8px 8px 20px #08090A,
                -3px -3px 12px #25272B;
    min-height: 255px;
}

.hero-label {
    color: #A1A1AA;
    font-size: 12px;
    letter-spacing: 3px;
}

.hero-title {
    font-size: 35px;
    font-weight: 750;
    color: #F5F5F5;
    margin-top: 15px;
}

.hero-description {
    color: #A1A1AA;
    font-size: 14px;
    max-width: 500px;
    line-height: 1.8;
}

.section-label {
    color: #A1A1AA;
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: 600;
}

</style>
""")


# ==========================================
# 4. LOAD DATA
# ==========================================

@st.cache_data
def get_data():
    return load_data()


df = get_data()


# ==========================================
# 5. EXCEL EXPORT
# ==========================================

def create_excel(result):

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        if isinstance(result, pd.DataFrame):

            result.to_excel(
                writer,
                sheet_name="Audit_Results",
                index=False
            )

        elif isinstance(result, dict):

            summary_df = pd.DataFrame(
                list(result.items()),
                columns=["Metric", "Value"]
            )

            summary_df.to_excel(
                writer,
                sheet_name="Audit_Summary",
                index=False
            )

        else:
            return None

    output.seek(0)

    return output.getvalue()


# ==========================================
# 6. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("## ◈ AUDITIQ")
    st.caption("I N T E L L I G E N C E   S Y S T E M")
    st.write("")

    st.markdown("### WORKSPACE")

    page = st.radio(
        "Navigation",
        ["Dashboard", "AI Assistant"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    render_html("""
    <div style="
        background:#222428;
        padding:14px;
        border-radius:12px;
        border:1px solid #3A3C41;
        line-height:2;
    ">
        <span style="color:#A3A3A3;">●</span>
        <span style="color:#E5E7EB;font-size:13px;">
            Audit engine online
        </span>
        <br>

        <span style="color:#A3A3A3;">●</span>
        <span style="color:#E5E7EB;font-size:13px;">
            Dataset loaded
        </span>
        <br>

        <span style="color:#A3A3A3;">●</span>
        <span style="color:#E5E7EB;font-size:13px;">
            Gemini integration ready
        </span>
    </div>
    """)

    st.divider()

    st.caption("AUDITIQ v1.0")
    st.caption("AI-powered financial investigation")


# ==========================================
# 7. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    summary = get_summary(df)
    fraud_counts = get_fraud_counts(df)

    st.markdown(
        '<p class="section-label">OVERVIEW / ANALYTICS</p>',
        unsafe_allow_html=True
    )

    st.title("Audit Dashboard")

    st.markdown(
        '<p class="small-muted">Monitor transaction activity, '
        'investigation flags and financial risk.</p>',
        unsafe_allow_html=True
    )

    st.write("")

    # --------------------------------------
    # HERO SECTION
    # --------------------------------------

    col1, col2 = st.columns([1.5, 1])

    with col1:

        render_html("""
        <div class="hero-card">

            <div class="hero-label">
                FINANCIAL INTELLIGENCE PLATFORM
            </div>

            <div class="hero-title">
                See beyond<br>the numbers.
            </div>

            <p class="hero-description">
                Analyze transaction behaviour, identify suspicious
                patterns and investigate financial risks with
                intelligent audit analytics.
            </p>

            <div style="
                margin-top:22px;
                color:#D4D4D8;
                font-size:12px;
                letter-spacing:2px;
            ">
                PRECISION • ANALYSIS • INSIGHT
            </div>

        </div>
        """)

    with col2:

        render_svg("""
        <div style="
            background:linear-gradient(145deg,#242629,#141518);
            border:1px solid #3B3D42;
            border-radius:20px;
            min-height:255px;
            display:flex;
            justify-content:center;
            align-items:center;
            box-shadow:8px 8px 20px #08090A;
        ">

        <svg viewBox="0 0 300 240"
             width="100%"
             xmlns="http://www.w3.org/2000/svg">

            <defs>

                <linearGradient id="metal"
                    x1="0" y1="0" x2="1" y2="1">

                    <stop offset="0%" stop-color="#F0F0F0"/>
                    <stop offset="50%" stop-color="#858990"/>
                    <stop offset="100%" stop-color="#33363C"/>

                </linearGradient>

                <linearGradient id="darkmetal"
                    x1="0" y1="0" x2="1" y2="1">

                    <stop offset="0%" stop-color="#777B83"/>
                    <stop offset="100%" stop-color="#202226"/>

                </linearGradient>

                <filter id="shadow">
                    <feGaussianBlur stdDeviation="7"/>
                </filter>

            </defs>

            <ellipse cx="150" cy="205" rx="90" ry="13"
                fill="#000000" opacity="0.65"
                filter="url(#shadow)"/>

            <circle cx="215" cy="65" r="29"
                fill="url(#metal)"/>

            <ellipse cx="205" cy="54" rx="10" ry="5"
                fill="#FFFFFF" opacity="0.5"/>

            <path d="M150 37 L207 59 L198 130
                Q185 174 150 193
                Q115 174 102 130
                L93 59 Z"
                fill="url(#darkmetal)"
                stroke="#BFC2C8"
                stroke-width="2"/>

            <path d="M150 51 L193 67 L186 126
                Q177 157 150 175
                Q123 157 114 126
                L107 67 Z"
                fill="#292C31"
                stroke="#777B83"
                stroke-width="1.5"/>

            <path d="M128 111 L144 127 L176 91"
                fill="none"
                stroke="#E5E7EB"
                stroke-width="8"
                stroke-linecap="round"
                stroke-linejoin="round"/>

            <path d="M48 130 L70 118 L92 130 L70 143 Z"
                fill="#D4D4D8"/>

            <path d="M48 130 L70 143 L70 168 L48 155 Z"
                fill="#737780"/>

            <path d="M70 143 L92 130 L92 155 L70 168 Z"
                fill="#3E4147"/>

            <ellipse cx="150" cy="205" rx="83" ry="12"
                fill="none"
                stroke="#777B83"
                stroke-width="1"
                opacity="0.5"/>

        </svg>

        </div>
        """)

    st.write("")

    # --------------------------------------
    # KEY PERFORMANCE INDICATORS
    # --------------------------------------

    st.markdown(
        '<p class="section-label">KEY PERFORMANCE INDICATORS</p>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Transactions",
        f"{summary['Total Transactions']:,}"
    )

    c2.metric(
        "Transactions Under Review",
        f"{summary['Transactions Under Review']:,}"
    )

    c3.metric(
        "High Risk Transactions",
        f"{int((df['Fraud_Score'] >= 2).sum()):,}"
    )

    c4.metric(
        "Review Percentage",
        f"{summary['Review Percentage']}%"
    )

    st.write("")

    # --------------------------------------
    # COLOURFUL RISK ANALYTICS
    # --------------------------------------

    st.markdown(
        '<p class="section-label">RISK ANALYTICS</p>',
        unsafe_allow_html=True
    )

    chart_layout = dict(
        template="plotly_dark",
        paper_bgcolor="#17181B",
        plot_bgcolor="#202226",
        font=dict(color="#E5E7EB"),
        margin=dict(l=25, r=25, t=45, b=35),
        height=350
    )

    left, right = st.columns(2)

    # 1. FRAUD SCORE DISTRIBUTION

    with left:

        st.subheader("Fraud Score Distribution")

        score_data = (
            df["Fraud_Score"]
            .value_counts()
            .sort_index()
            .rename_axis("Fraud Score")
            .reset_index(name="Transactions")
        )

        score_data["Fraud Score"] = (
            "Score " + score_data["Fraud Score"].astype(str)
        )

        score_colors = {
            "Score 0": "#22D3EE",
            "Score 1": "#A78BFA",
            "Score 2": "#FBBF24",
            "Score 3": "#FB7185"
        }

        fig = px.bar(
            score_data,
            x="Fraud Score",
            y="Transactions",
            color="Fraud Score",
            color_discrete_map=score_colors,
            text="Transactions"
        )

        fig.update_layout(
            template="plotly_dark",
    paper_bgcolor="#17181B",
    plot_bgcolor="#202226",
    font=dict(color="#E5E7EB"),
    margin=dict(l=25, r=25, t=45, b=35),
    height=320,
    showlegend=False,
    xaxis_title="",
    yaxis_title="Transactions"
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    # 2. AUDIT STATUS DONUT CHART

    with right:

        st.subheader("Audit Status Distribution")

        status_data = (
            df["Audit_Status"]
            .value_counts()
            .rename_axis("Audit Status")
            .reset_index(name="Transactions")
        )

        fig = px.pie(
            status_data,
            names="Audit Status",
            values="Transactions",
            hole=0.65,
            color="Audit Status",
            color_discrete_map={
                "Review": "#FB7185",
                "Normal": "#22D3EE"
            }
        )

        fig.update_layout(
            **chart_layout,
            showlegend=True,
            legend=dict(orientation="h", y=-0.12)
        )

        fig.update_traces(
            textinfo="label+percent",
            marker=dict(
                line=dict(color="#17181B", width=3)
            )
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    # 3. FRAUD INDICATORS

    st.subheader("Fraud Indicator Analysis")

    indicator_data = pd.DataFrame({
        "Indicator": [
            "High Value",
            "Suspicious Hour",
            "Large Refund"
        ],
        "Transactions": [
            int(df["High_Value"].sum()),
            int(df["Suspicious_Hour"].sum()),
            int(df["Large_Refund"].sum())
        ]
    })

    fig = px.bar(
        indicator_data,
        x="Indicator",
        y="Transactions",
        color="Indicator",
        color_discrete_sequence=[
            "#A78BFA",
            "#22D3EE",
            "#FBBF24"
        ],
        text="Transactions"
    )

    fig.update_layout(
       template="plotly_dark",
        paper_bgcolor="#17181B",
        plot_bgcolor="#202226",
        font=dict(color="#E5E7EB"),
        margin=dict(l=25, r=25, t=45, b=35),
        height=320,
        showlegend=False,
        xaxis_title="",
        yaxis_title="Transactions"
    )

    fig.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    st.plotly_chart(
        fig,
        width="stretch"
    )

    # --------------------------------------
    # INVESTIGATION INSIGHTS
    # --------------------------------------

    st.markdown(
        '<p class="section-label">INVESTIGATION INSIGHTS</p>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:

        st.subheader("Top Employees by Review Rate")

        employee_data = get_employee_analysis(df).head(10)

        st.dataframe(
            employee_data,
            width="stretch",
            hide_index=True
        )

    with right:

        st.subheader("Top Branches by Review Rate")

        branch_data = get_branch_analysis(df).head(10)

        st.dataframe(
            branch_data,
            width="stretch",
            hide_index=True
        )

    st.write("")

    # --------------------------------------
    # FRAUD INDICATOR METRICS
    # --------------------------------------

    st.subheader("Fraud Indicators")

    a, b, c = st.columns(3)

    a.metric(
        "High Value",
        f"{fraud_counts['High Value Transactions']:,}"
    )

    b.metric(
        "Suspicious Hours",
        f"{fraud_counts['Suspicious Hour Transactions']:,}"
    )

    c.metric(
        "Large Refunds",
        f"{fraud_counts['Large Refund Transactions']:,}"
    )

    st.caption(
        "Review flags indicate transactions requiring investigation, "
        "not confirmed fraud."
    )


# ==========================================
# 8. AI ASSISTANT PAGE
# ==========================================

elif page == "AI Assistant":

    st.markdown(
        '<p class="section-label">INTELLIGENCE / CONVERSATION</p>',
        unsafe_allow_html=True
    )

    st.title("AI Audit Assistant")

    st.markdown(
        '<p class="small-muted">Ask questions, investigate patterns '
        'and retrieve transaction-level evidence.</p>',
        unsafe_allow_html=True
    )

    # --------------------------------------
    # SESSION STATE
    # --------------------------------------

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # --------------------------------------
    # WELCOME SECTION
    # --------------------------------------

    if not st.session_state.messages:

        render_html("""
        <div class="hero-card" style="margin:20px 0;">

            <div class="hero-label">
                YOUR INTELLIGENT INVESTIGATION PARTNER
            </div>

            <div class="hero-title" style="font-size:30px;">
                What would you<br>like to investigate?
            </div>

            <p class="hero-description">
                Ask questions about transactions, fraud scores,
                employees, branches, refunds and audit patterns.
            </p>

        </div>
        """)

        st.subheader("Suggested Investigations")

        suggestions = [
            "Give me the complete audit summary",
            "Show all transactions with Fraud Score 3",
            "Show high-value transactions for employee E093",
            "Which branches have the highest review rates?",
            "Show transactions with refunds above 50000",
            "Analyse the fraud indicators"
        ]

        suggestion_columns = st.columns(2)

        for i, suggestion in enumerate(suggestions):

            with suggestion_columns[i % 2]:

                if st.button(
                    suggestion,
                    key=f"suggestion_{i}",
                    width="stretch"
                ):

                    st.session_state.pending_question = suggestion
                    st.rerun()

    # --------------------------------------
    # DISPLAY CHAT HISTORY
    # --------------------------------------

    for i, message in enumerate(st.session_state.messages):

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            result = message.get("result")

            if isinstance(result, pd.DataFrame):

                st.caption(
                    f"{len(result):,} matching transactions"
                )

                if not result.empty:

                    st.dataframe(
                        result.head(100),
                        width="stretch",
                        hide_index=True
                    )

                    st.caption(
                        "Showing maximum 100 records. "
                        "Download Excel for the complete result."
                    )

                    excel_data = create_excel(result)

                    st.download_button(
                        "Download Investigation Excel",
                        data=excel_data,
                        file_name="AI_Audit_Investigation.xlsx",
                        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                        key=f"download_{i}"
                    )

            elif isinstance(result, dict):

                st.json(result)

                excel_data = create_excel(result)

                st.download_button(
                    "Download Summary Excel",
                    data=excel_data,
                    file_name="AI_Audit_Summary.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    key=f"summary_download_{i}"
                )

    # --------------------------------------
    # CHAT INPUT
    # --------------------------------------

    question = st.chat_input(
        "Ask anything about your audit data..."
    )

    if "pending_question" in st.session_state:

        question = st.session_state.pop("pending_question")

    # --------------------------------------
    # PROCESS QUESTION
    # --------------------------------------

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.spinner("AI is investigating your data..."):

            try:

                explanation, result = ask_audit_agent(question)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": explanation,
                    "result": result
                })

            except Exception as error:

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": f"Unable to process your question: {error}",
                    "result": None
                })

        st.rerun()

    # --------------------------------------
    # CLEAR CONVERSATION
    # --------------------------------------

    if st.session_state.messages:

        if st.button("Clear Conversation"):

            st.session_state.messages = []
            st.rerun()
