import uuid

import streamlit as st
from langgraph.types import Command

from src.graph import build_graph


st.set_page_config(
    page_title="Customer Support Agent",
    page_icon="🤖",
    layout="wide",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        :root {
            --bg-1: #f5f1eb;
            --bg-2: #efeae4;
            --panel: rgba(255,255,255,0.68);
            --panel-strong: rgba(255,255,255,0.84);
            --stroke: rgba(28, 24, 22, 0.08);
            --text: #1d1b1a;
            --muted: #5d5854;
            --soft: #9a9189;
            --shadow: rgba(14, 12, 11, 0.08);
            --luxury: #1c1918;
            --luxury-2: #3a332f;
            --gold: #c9b39a;
        }

        html, body, [data-testid="stAppViewContainer"] {
            font-family: 'Inter', sans-serif;
            background: radial-gradient(circle at top left, rgba(255,255,255,0.9), transparent 28%),
                        linear-gradient(135deg, var(--bg-1) 0%, var(--bg-2) 45%, #f2efe9 100%);
            color: var(--text);
        }

        .stApp {
            background: transparent;
        }

        .block-container {
            padding-top: 1.9rem;
            padding-bottom: 2.5rem;
            max-width: 1220px;
        }

        [data-testid="stSidebar"] {
            background: rgba(255,255,255,0.52);
            border-right: 1px solid rgba(29,27,26,0.08);
            backdrop-filter: blur(18px);
            -webkit-backdrop-filter: blur(18px);
        }

        .card {
            background: linear-gradient(180deg, rgba(255,255,255,0.82), rgba(255,255,255,0.72));
            border: 1px solid var(--stroke);
            border-radius: 28px;
            padding: 1.5rem 1.4rem;
            box-shadow: 0 18px 40px rgba(30, 24, 20, 0.05);
            margin-bottom: 1rem;
        }

        .header-pill {
            display: inline-flex;
            align-items: center;
            background: rgba(255,255,255,0.5);
            color: var(--muted);
            border: 1px solid rgba(29,27,26,0.08);
            padding: 0.42rem 0.9rem;
            border-radius: 999px;
            font-size: 0.68rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            margin-bottom: 0.9rem;
            box-shadow: inset 0 1px 0 rgba(255,255,255,0.8);
        }

        .big-title {
            font-size: clamp(2.6rem, 3.3vw, 4rem);
            line-height: 0.98;
            letter-spacing: -0.085em;
            font-weight: 700;
            margin-bottom: 0.5rem;
            color: var(--text);
        }

        .muted {
            color: var(--muted);
            font-size: 1.05rem;
            line-height: 1.72;
            max-width: 820px;
        }

        .stButton > button {
            border-radius: 999px;
            border: 1px solid rgba(28,25,24,0.08);
            background: linear-gradient(180deg, #1f1a18 0%, #141211 100%);
            color: #f9f7f3;
            font-weight: 600;
            letter-spacing: 0.01em;
            padding: 0.8rem 1.4rem;
            box-shadow: 0 16px 28px rgba(20, 18, 17, 0.18);
            transition: transform 0.18s ease, box-shadow 0.18s ease, opacity 0.18s ease;
        }

        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 18px 30px rgba(20, 18, 17, 0.22);
            opacity: 0.98;
        }

        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea,
        .stSelectbox > div > div {
            border-radius: 16px !important;
            border: 1px solid rgba(29,27,26,0.09) !important;
            background: rgba(255,255,255,0.7) !important;
            box-shadow: inset 0 1px 2px rgba(18, 15, 13, 0.02) !important;
            color: var(--text) !important;
        }

        .stTextInput > div > div > input:focus,
        .stTextArea > div > div > textarea:focus,
        .stSelectbox > div > div:focus {
            border-color: rgba(28,25,24,0.2) !important;
            box-shadow: 0 0 0 3px rgba(201,179,154,0.18) !important;
        }

        .success-box {
            background: linear-gradient(180deg, rgba(255,255,255,0.88), rgba(250,247,243,0.8));
            border: 1px solid rgba(29,27,26,0.08);
            border-radius: 28px;
            padding: 1.3rem 1.4rem;
            color: var(--text);
            box-shadow: 0 16px 40px rgba(18, 14, 12, 0.06);
        }

        .success-box h3 {
            margin-top: 0;
            margin-bottom: 0.4rem;
        }

        .stSuccess {
            background: linear-gradient(180deg, #f8f6f3 0%, #f1ece7 100%);
            border: 1px solid rgba(29,27,26,0.08);
            color: var(--text);
            border-radius: 14px;
            padding: 0.9rem 1rem;
        }

        .stInfo {
            background: rgba(255,255,255,0.58);
            border: 1px solid rgba(29,27,26,0.08);
            color: var(--text);
            border-radius: 14px;
        }

        code {
            background: #1d1a19;
            color: #f4efe9;
            border-radius: 12px;
            padding: 0.8rem 0.9rem;
            border: 1px solid rgba(255,255,255,0.06);
        }

        .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
            color: var(--luxury-2);
            letter-spacing: -0.04em;
        }

        .stTabs [role="tablist"] {
            border-bottom: 1px solid rgba(29,27,26,0.08);
        }

        .stTabs [role="tab"] {
            color: var(--muted);
            border-radius: 999px;
            padding: 0.5rem 0.9rem;
        }

        .stTabs [role="tab"][aria-selected="true"] {
            background: rgba(255,255,255,0.6);
            border: 1px solid rgba(29,27,26,0.08);
            color: var(--text);
        }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def get_graph():
    return build_graph()


def _format_interrupt(interrupt_value: dict) -> str:
    lines = []
    for key, value in interrupt_value.items():
        if key == "expected_reply_format":
            continue
        if isinstance(value, dict):
            lines.append(f"{key}:")
            for k, v in value.items():
                lines.append(f"  {k}: {v}")
        else:
            lines.append(f"{key}: {value}")
    return "\n".join(lines)


def _get_config(customer_id: str) -> dict:
    existing_thread = st.session_state.get("thread_id")
    if existing_thread:
        return {"configurable": {"thread_id": existing_thread}}

    thread_id = f"{customer_id.strip() or 'CUST_0000'}-{uuid.uuid4().hex[:8]}"
    st.session_state.thread_id = thread_id
    return {"configurable": {"thread_id": thread_id}}


def _handle_interrupt(result: dict, config: dict) -> None:
    interrupts = result.get("__interrupt__")
    if not interrupts:
        st.session_state.result = result
        st.session_state.pending_interrupt = None
        return

    interrupt_obj = interrupts[0]
    interrupt_value = interrupt_obj.value if hasattr(interrupt_obj, "value") else interrupt_obj
    st.session_state.pending_interrupt = interrupt_value
    st.session_state.result = result
    st.session_state.config = config


def reset_case() -> None:
    st.session_state.pop("thread_id", None)
    st.session_state.pop("config", None)
    st.session_state.pop("result", None)
    st.session_state.pop("pending_interrupt", None)


st.markdown('<div class="header-pill">Support workflow</div>', unsafe_allow_html=True)
st.markdown('<div class="big-title">Customer Support Agent</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="muted">A friendly workspace for reviewing, routing, and resolving customer issues with human approval checkpoints and AI-assisted recommendations.</div>',
    unsafe_allow_html=True,
)

if "graph" not in st.session_state:
    st.session_state.graph = get_graph()

if "result" not in st.session_state:
    st.session_state.result = None
if "pending_interrupt" not in st.session_state:
    st.session_state.pending_interrupt = None
if "config" not in st.session_state:
    st.session_state.config = None

with st.sidebar:
    st.subheader("Start a new case")
    with st.form("new_ticket_form"):
        customer_id = st.text_input("Customer ID", value="CUST_1001")
        customer_message = st.text_area(
            "Customer message",
            height=180,
            placeholder="Tell us what happened...",
        )
        submitted = st.form_submit_button("Run workflow")

        if submitted and customer_message.strip():
            reset_case()
            config = _get_config(customer_id)
            ticket_input = {
                "customer_id": customer_id.strip() or "CUST_0000",
                "customer_message": customer_message.strip(),
            }
            result = st.session_state.graph.invoke(ticket_input, config=config)
            _handle_interrupt(result, config)
            st.rerun()

    st.divider()
    st.button("Clear session", on_click=reset_case)

if st.session_state.pending_interrupt:
    interrupt_value = st.session_state.pending_interrupt
    stage = interrupt_value.get("stage", "review")

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Review needed")
    st.info("A human check is required before the workflow can continue.")
    st.code(_format_interrupt(interrupt_value), language="text")
    st.markdown('</div>', unsafe_allow_html=True)

    with st.form("human_review_form"):
        if stage == "classification_review":
            decision = st.selectbox("Decision", ["approved", "escalate"], index=0)
            notes = st.text_area("Notes", placeholder="Optional reviewer notes")
            submitted = st.form_submit_button("Submit review")

            if submitted:
                payload = {"decision": decision, "notes": notes.strip()}
                result = st.session_state.graph.invoke(
                    Command(resume=payload),
                    config=st.session_state.config,
                )
                _handle_interrupt(result, st.session_state.config)
                st.rerun()

        elif stage == "final_response_review":
            decision = st.selectbox("Decision", ["approve", "edit", "escalate"], index=0)
            notes = st.text_area("Notes", placeholder="Optional reviewer notes")
            edited_response = st.text_area(
                "Edited response",
                value=interrupt_value.get("draft_response", ""),
                height=150,
            )
            submitted = st.form_submit_button("Submit review")

            if submitted:
                payload = {"decision": decision, "notes": notes.strip()}
                if decision == "edit":
                    payload["edited_response"] = edited_response.strip() or interrupt_value.get(
                        "draft_response", ""
                    )
                result = st.session_state.graph.invoke(
                    Command(resume=payload),
                    config=st.session_state.config,
                )
                _handle_interrupt(result, st.session_state.config)
                st.rerun()

elif st.session_state.result is not None:
    result = st.session_state.result
    status = result.get("status", "unknown")
    final_response = result.get("final_response", result.get("draft_response", "(no response)"))

    st.markdown('<div class="success-box">', unsafe_allow_html=True)
    st.subheader("Final result")
    st.success(f"Status: {status}")
    st.write(final_response)
    st.markdown('</div>', unsafe_allow_html=True)

    with st.expander("View case details"):
        st.json(result)

else:
    st.markdown(
        """
        <div class="card">
            <h3>Ready to help</h3>
            <p>Open the sidebar and enter a customer issue to start the support workflow.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.info("This browser version is a friendly companion to the CLI app in main.py.")
