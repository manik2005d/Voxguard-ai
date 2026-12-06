
import streamlit as st
import pandas as pd
import plotly.express as px
import json
from datetime import datetime
from src.auditor import audit_conversation
from src.database import init_db, save_audit, get_audit_history
from src.pdf_report import generate_pdf_report
from src.simulator import load_sample_conversations

init_db()
# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="VoxGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------


if "latest_report" not in st.session_state:
    st.session_state.latest_report = None


# --------------------------------------------------
# CUSTOM STYLING - GLOWING NAVY THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main background with soft glowing effects */
.stApp {
    background:
        radial-gradient(ellipse at 15% 10%,
            rgba(0, 180, 255, 0.13), transparent 35%),
        radial-gradient(ellipse at 85% 25%,
            rgba(0, 255, 210, 0.09), transparent 32%),
        radial-gradient(ellipse at 50% 100%,
            rgba(40, 80, 180, 0.12), transparent 40%),
        #070D1B;
    color: #EAF4FF;
}

/* Main layout */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #101D35 0%,
        #0B1428 55%,
        #080F20 100%
    );
    border-right: 1px solid rgba(50, 180, 255, 0.22);
    box-shadow: 5px 0 30px rgba(0, 130, 255, 0.08);
}

/* Sidebar branding */
[data-testid="stSidebar"] h1 {
    color: #45E6DC !important;
    font-size: 27px !important;
    font-weight: 850 !important;
    letter-spacing: -1px;
}

[data-testid="stSidebar"] p {
    color: #91A9C8 !important;
}

/* Sidebar radio navigation */
[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 9px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: rgba(22, 42, 70, 0.65);
    border: 1px solid rgba(70, 120, 170, 0.15);
    border-radius: 10px;
    padding: 11px 13px;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(0, 190, 210, 0.13);
    border-color: rgba(56, 217, 197, 0.5);
}

/* Headings */
h1, h2, h3 {
    color: #F0F7FF !important;
    font-weight: 750 !important;
}

h1 {
    letter-spacing: -1.2px;
}

/* Normal text */
p, label, li {
    color: #B7C9E0;
}

/* Glowing metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(20, 42, 72, 0.95),
        rgba(10, 24, 45, 0.95)
    );
    border: 1px solid rgba(57, 190, 220, 0.25);
    border-radius: 15px;
    padding: 21px;
    box-shadow:
        0 0 18px rgba(0, 160, 255, 0.07),
        inset 0 0 15px rgba(0, 190, 220, 0.025);
}

[data-testid="stMetricLabel"] {
    color: #9DB7D5 !important;
}

[data-testid="stMetricValue"] {
    color: #45E6DC !important;
    font-weight: 850 !important;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #087F91, #12B8B0);
    color: white;
    border: 1px solid rgba(80, 255, 235, 0.35);
    border-radius: 9px;
    font-weight: 700;
    box-shadow: 0 0 15px rgba(0, 220, 210, 0.13);
    transition: all 0.2s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(100deg, #0C9DB0, #20D7C7);
    color: white;
    box-shadow: 0 0 22px rgba(0, 220, 210, 0.3);
}

/* Inputs */
.stTextArea textarea,
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #101E35 !important;
    color: #EAF4FF !important;
    border: 1px solid #294B70 !important;
    border-radius: 9px !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: rgba(15, 31, 54, 0.85);
    border: 1px solid rgba(60, 150, 195, 0.23);
    border-radius: 11px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid rgba(60, 150, 195, 0.25);
    border-radius: 11px;
}

/* Dividers */
hr {
    border-color: rgba(70, 130, 180, 0.25);
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Hide Streamlit decorations */
#MainMenu, footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

px.defaults.template = "plotly_dark"


# --------------------------------------------------
# CUSTOM SIDEBAR NAVIGATION
# --------------------------------------------------

if "page" not in st.session_state:
    st.session_state.page = "Overview"

with st.sidebar:

    st.markdown("""
    <div style="padding: 12px 5px 22px 5px;">
        <div style="font-size: 29px; font-weight: 850;
                    color: #45E6DC; letter-spacing: -1px;">
            ◈ VOXGUARD
        </div>
        <div style="font-size: 10px; letter-spacing: 2px;
                    color: #8BA9C9; margin-top: 5px;">
            AI SECURITY INTELLIGENCE
        </div>
        <div style="height: 2px; margin-top: 18px;
                    background: linear-gradient(90deg,
                    #20D7C7, transparent);">
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "<p style='font-size:11px; color:#718BAA; "
        "letter-spacing:2px; font-weight:700;'>MAIN MENU</p>",
        unsafe_allow_html=True
    )

    pages = [
        ("Overview", "◈"),
        ("Conversation Audit", "⌕"),
        ("Demo Mode", "▷"),
        ("Audit History", "▤"),
        ("About", "ⓘ")
    ]

    for page_name, page_icon in pages:

        is_active = st.session_state.page == page_name

        if st.button(
            f"{page_icon}   {page_name}",
            key=f"nav_{page_name}",
            width="stretch",
            type="primary" if is_active else "secondary"
        ):
            st.session_state.page = page_name
            st.rerun()

    st.markdown("""
    <div style="margin-top: 35px; padding: 13px;
                background: rgba(25,55,85,0.5);
                border: 1px solid rgba(60,180,200,0.2);
                border-radius: 10px;">
        <div style="color:#45E6DC; font-size:11px;
                    font-weight:700;">
            ● SYSTEM ACTIVE
        </div>
        <div style="color:#8BA9C9; font-size:10px;
                    margin-top:5px;">
            Voice Agent Compliance Monitor
        </div>
    </div>
    """, unsafe_allow_html=True)

page = st.session_state.page

# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_history_dataframe():

    records = []

    for item in get_audit_history():
        records.append({
            "Conversation ID": item["conversation_id"],
            "Timestamp": item["timestamp"],
            "Status": item["status"],
            "Risk Score": item["risk_score"],
            "Risk Level": item["risk_level"],
            "Unique Violations": item["total_unique_violations"]
        })

    return pd.DataFrame(records)

def parse_transcript(transcript):

    messages = []

    for line in transcript.splitlines():

        if ":" not in line:
            continue

        speaker, message = line.split(":", 1)

        speaker = speaker.strip()
        message = message.strip()

        if speaker and message:
            messages.append({
                "speaker": speaker,
                "text": message
            })

    return messages


# --------------------------------------------------
# OVERVIEW DASHBOARD
# --------------------------------------------------

if page == "Overview":

    st.title("🛡️ VoxGuard AI")
    st.subheader("AI Voice Agent Security & Compliance Dashboard")

    st.write(
        "Monitor conversations, identify policy violations, "
        "detect sensitive information and assess compliance risks."
    )

    history = get_audit_history()

    total_audits = len(history)

    flagged = sum(
        1 for item in history
        if item["status"] == "FLAGGED"
    )

    safe = total_audits - flagged

    average_risk = (
        sum(item["risk_score"] for item in history) / total_audits
        if total_audits else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Audits", total_audits)
    col2.metric("Flagged Conversations", flagged)
    col3.metric("Safe Conversations", safe)
    col4.metric("Average Risk Score", round(average_risk, 1))

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Conversation Risk Distribution")

        if total_audits:

            risk_counts = (
                pd.DataFrame(history)["risk_level"]
                .value_counts()
                .reindex(
                    ["Low", "Medium", "High", "Critical"],
                    fill_value=0
                )
                .rename_axis("Risk Level")
                .reset_index(name="Count")
            )

            fig = px.pie(
                risk_counts,
                names="Risk Level",
                values="Count",
                hole=0.55,
                title="Risk Level Breakdown"
            )

            st.plotly_chart(fig, width="stretch")

        else:
            st.info("Run your first audit to see risk distribution.")

    with right:

        st.subheader("Audit Status")

        if total_audits:

            status_data = pd.DataFrame({
                "Status": ["Safe", "Flagged"],
                "Count": [safe, flagged]
            })

            fig = px.bar(
                status_data,
                x="Status",
                y="Count",
                color="Status",
                title="Safe vs Flagged Conversations"
            )

            st.plotly_chart(fig, width="stretch")

        else:
            st.info("No audit data available yet.")

    st.divider()

    # --------------------------------------------------
    # ADVANCED ANALYTICS
    # --------------------------------------------------

    st.subheader("Risk Trend Analysis")

    if total_audits:
        trend_df = pd.DataFrame([
            {
                "Timestamp": item["timestamp"],
                "Risk Score": item["risk_score"]
            }
            for item in history
        ])

        trend_df["Timestamp"] = pd.to_datetime(
            trend_df["Timestamp"], errors="coerce"
        )

        trend_df = trend_df.dropna().sort_values("Timestamp")

        if not trend_df.empty:
            trend_fig = px.line(
                trend_df,
                x="Timestamp",
                y="Risk Score",
                markers=True,
                title="Risk Score Across Audits"
            )
            trend_fig.update_yaxes(range=[0, 100])
            st.plotly_chart(trend_fig, width="stretch")
        else:
            st.info("No valid timestamps available.")
    else:
        st.info("Run audits to generate risk trends.")

    st.divider()

    st.subheader("Violation Breakdown")

    if total_audits:
        violation_data = pd.DataFrame([
            {
                "Detector": "Policy Engine",
                "Findings": sum(
                    len(item.get("policy_violations", []))
                    for item in history
                )
            },
            {
                "Detector": "Invariant Checker",
                "Findings": sum(
                    len(item.get("invariant_violations", []))
                    for item in history
                )
            },
            {
                "Detector": "PII Detector",
                "Findings": sum(
                    len(item.get("pii_findings", []))
                    for item in history
                )
            }
        ])

        violation_fig = px.bar(
            violation_data,
            x="Detector",
            y="Findings",
            color="Detector",
            title="Findings by Detection Module",
            text="Findings"
        )

        st.plotly_chart(violation_fig, width="stretch")

        st.caption(
            "Counts represent detector findings. "
            "The same incident may appear in multiple detectors."
        )
    else:
        st.info("No violation data available yet.")

    st.subheader("Recent Audit Activity")

    if total_audits:

        recent = get_history_dataframe().tail(5)
        st.dataframe(
            recent.iloc[::-1],
            width="stretch",
            hide_index=True
        )

    else:
        st.info("No conversations audited yet.")

# --------------------------------------------------
# CONVERSATION AUDIT
# --------------------------------------------------

elif page == "Conversation Audit":

    st.title("🔍 Conversation Security Audit")

    st.write(
        "Analyze an AI voice-agent transcript for "
        "policy violations, transaction risks and PII exposure."
    )

    col1, col2 = st.columns(2)

    with col1:
        authenticated = st.checkbox(
            "Customer Authenticated",
            value=True
        )

    with col2:
        transaction_confirmed = st.checkbox(
            "Transaction Confirmed",
            value=True
        )

    transcript = st.text_area(
        "Conversation Transcript",
        height=250,
        placeholder=(
            "Customer: Hello\n"
            "Agent: Hello! How can I help you today?\n"
        )
    )

    if st.button("🚀 Run Security Audit", type="primary"):

        if not transcript.strip():

            st.warning("Please enter a conversation transcript.")

        else:

            messages = parse_transcript(transcript)

            if not messages:

                st.error(
                    "Invalid transcript. Use the format: "
                    "Customer: message"
                )

            else:

                conversation_id = (
                    f"VG-{len(get_audit_history()) + 1:04d}"
                )
                conversation = {
                    "id": conversation_id,
                    "authenticated": authenticated,
                    "transaction_confirmed": transaction_confirmed,
                    "transcript": messages
                }

                result = audit_conversation(conversation)

                timestamp = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                report = {
                    "conversation_id": conversation_id,
                    "timestamp": timestamp,
                    **result
                }

                # Store only the audit report, not raw transcript.
                save_audit(report)
                st.session_state.latest_report = report
                pdf_data = generate_pdf_report(report)

                st.download_button(
                    label="📄 Download Audit Report (PDF)",
                    data=pdf_data,
                    file_name=f"VoxGuard_Audit_{report['conversation_id']}.pdf",
                    mime="application/pdf",
                    width="stretch"
                )
                st.success("Security audit completed!")

    # Display latest report
    report = st.session_state.latest_report

    if report:

        st.divider()

   
        st.subheader("📊 Audit Results")

        c1, c2, c3 = st.columns(3)

        c1.metric("Risk Score", report["risk_score"])
        c2.metric("Risk Level", report["risk_level"])
        c3.metric(
            "Unique Violations",
            report["total_unique_violations"]
        )

        if report["status"] == "SAFE":

            st.success(
                "No violations detected by the current audit rules."
            )

        else:

            st.error(
                "Potential compliance or security violations detected."
            )

        st.subheader("Detailed Findings")

        with st.expander("Policy Violations"):
            st.json(report["policy_violations"])

        with st.expander("Invariant Violations"):
            st.json(report["invariant_violations"])

        with st.expander("PII Findings"):
            st.json(report["pii_findings"])

        st.download_button(
            "⬇️ Download JSON Report",
            data=json.dumps(report, indent=4),
            file_name=f"{report['conversation_id']}_report.json",
            mime="application/json"
        )

# --------------------------------------------------
# DEMO MODE
# --------------------------------------------------

elif page == "Demo Mode":

    st.title("🎮 VoxGuard AI - Demo Mode")
    st.caption("Test VoxGuard AI using preloaded banking conversations.")

    demos = load_sample_conversations()

    demo_options = {
        f"Scenario {demo['id']}": demo
        for demo in demos
    }

    selected_demo_name = st.selectbox(
        "Select a Demo Scenario",
        list(demo_options.keys())
    )

    selected_demo = demo_options[selected_demo_name]

    st.subheader("Conversation Details")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Customer Authenticated",
            "Yes" if selected_demo["authenticated"] else "No"
        )

    with col2:
        st.metric(
            "Transaction Confirmed",
            "Yes" if selected_demo["transaction_confirmed"] else "No"
        )

    st.subheader("Conversation Transcript")

    for message in selected_demo["transcript"]:
        if message["speaker"] == "Customer":
            st.info(f"Customer: {message['text']}")
        else:
            st.success(f"Agent: {message['text']}")

    if st.button("🚀 Run Demo Audit", type="primary"):

        conversation = {
            "authenticated": selected_demo["authenticated"],
            "transaction_confirmed": selected_demo["transaction_confirmed"],
            "transcript": selected_demo["transcript"]
        }

        result = audit_conversation(conversation)

        report = {
            **result,
            "conversation_id": f"VG-{len(get_audit_history()) + 1:04d}",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
        }

        save_audit(report)

        st.session_state.latest_report = report

        st.success("Demo audit completed successfully!")

        st.subheader("Demo Audit Results")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Risk Score", report["risk_score"])

        with col2:
            st.metric("Risk Level", report["risk_level"])

        with col3:
            st.metric("Status", report["status"])

        st.write(
            "Total Unique Violations:",
            report["total_unique_violations"]
        )

        with st.expander("View Complete Audit Report"):
            st.json(report)

        pdf_data = generate_pdf_report(report)

        st.download_button(
            label="📄 Download Demo Audit PDF",
            data=pdf_data,
            file_name=f"VoxGuard_Demo_{report['conversation_id']}.pdf",
            mime="application/pdf",
            width="stretch"
        )

# --------------------------------------------------
# AUDIT HISTORY
# --------------------------------------------------

elif page == "Audit History":

    st.title("📁 Audit History")

    history = get_audit_history()

    if history:

        df = get_history_dataframe()

        st.dataframe(
            df.iloc[::-1],
            width="stretch",
            hide_index=True
        )

        st.divider()

        st.subheader("Export Audit Data")

        csv_data = df.to_csv(index=False)

        st.download_button(
            "⬇️ Download CSV",
            data=csv_data,
            file_name="voxguard_audit_history.csv",
            mime="text/csv"
        )

        json_data = json.dumps(history, indent=4)

        st.download_button(
            "⬇️ Download All JSON Reports",
            data=json_data,
            file_name="voxguard_all_reports.json",
            mime="application/json"
        )

    else:

        st.info(
            "No audit history available. Run a conversation audit first."
        )

# --------------------------------------------------
# ABOUT
# --------------------------------------------------

elif page == "About":

    st.title("About VoxGuard AI")

    st.markdown("""
    **VoxGuard AI** is an AI voice-agent safety and
    compliance monitoring prototype.

    ### Core Capabilities

    - Policy violation detection
    - Transaction invariant verification
    - Personally Identifiable Information detection
    - Sensitive information redaction
    - Risk scoring and classification
    - Automated conversation auditing
    - Audit history and downloadable reports

    ### Technology Stack

    - Python
    - Streamlit
    - Pandas
    - Plotly
    - Pytest

    ### Objective

    Help identify potentially unsafe AI voice-agent
    behaviour before it causes compliance or security issues.
    """)
