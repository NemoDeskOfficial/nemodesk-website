import streamlit as st
from datetime import datetime

# ============================================================
# NEMO DESK — Official landing page
# Python-only application source. Requires:
#   pip install streamlit
# Run with:
#   streamlit run app.py
# ============================================================

st.set_page_config(
    page_title="NEMO Desk | Business Management & CA Practice Platform",
    page_icon="🟦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Update these only after the real application destinations exist.
APP_LOGIN_URL = "#"
APP_REGISTER_URL = "https://app.nemodesk.in/register"
CONTACT_EMAIL = "contact@nemodesk.in"

# Keep feature claims aligned with what has actually been implemented.
# Replace these destinations with verified product URLs when available.
BUSINESS_DESK_URL = "#business-desk"
AUDIT_DESK_URL = "#audit-desk"

st.session_state.setdefault("active_page", "Home")
st.session_state.setdefault("login_message", "")
st.session_state.setdefault("logged_in", False)
st.session_state.setdefault("selected_product", None)
st.session_state.setdefault("contact_message", "")

NAV_ITEMS = ["Home", "Business Desk", "Audit Desk", "Features", "Contact"]

# ---------- Reusable Python UI helpers ----------

def section_heading(eyebrow: str, heading: str, description: str = ""):
    st.caption(eyebrow.upper())
    st.header(heading)
    if description:
        st.write(description)


def product_card(title, headline, description, bullets, button_label, key):
    with st.container(border=True):
        st.subheader(title)
        st.markdown(f"### {headline}")
        st.write(description)
        for item in bullets:
            st.write(f"✓ {item}")
        if st.button(button_label, key=key, use_container_width=True):
            st.session_state.selected_product = title
            st.session_state.active_page = title
            st.rerun()


def workflow_step(number, title, description, icon):
    with st.container(border=True):
        st.markdown(f"## {icon}  {str(number).zfill(2)}")
        st.subheader(title)
        st.write(description)


def show_contact_form():
    with st.form("nemo_contact_form", clear_on_submit=False):
        name = st.text_input("Your name")
        email = st.text_input("Email address")
        role = st.selectbox(
    "I am a",
    ["Business owner", "Chartered Accountant", "Accounting firm", "Other"],
        )
        message = st.text_area("How can we help?")
        submitted = st.form_submit_button("Prepare enquiry", type="primary")
        if submitted:
            if not name.strip() or not email.strip() or not message.strip():
                st.warning("Please complete your name, email address and message.")
            else:
                st.session_state.contact_message = (
                    f"mailto:{CONTACT_EMAIL}"
                    f"?subject=NEMO%20Desk%20enquiry"
                    f"&body=Name:%20{name}%0AEmail:%20{email}"
                    f"%0ARole:%20{role}%0A%0A{message}"
                )
                st.success("Your enquiry is ready. Use the email link below to send it.")
                st.link_button("Open email draft", st.session_state.contact_message)


# ---------- Header and navigation ----------

header_left, header_right = st.columns([1.25, 4.75], vertical_alignment="center")
with header_left:
    st.markdown("## 🟦 NEMO DESK")
    st.caption("One connected workspace")

with header_right:
    nav_cols = st.columns([1, 1.35, 1.15, 0.9, 0.8, 0.8, 1.0])
    for col, item in zip(nav_cols[:5], NAV_ITEMS):
        with col:
            if st.button(item, key=f"nav_{item}", use_container_width=True):
                st.session_state.active_page = item
                st.rerun()
    with nav_cols[5]:
        if st.button("Login", use_container_width=True):
            st.session_state.active_page = "Login"
            st.rerun()
    with nav_cols[6]:
        st.link_button("Get Started", APP_REGISTER_URL, type="primary", use_container_width=True)

st.divider()

page = st.session_state.active_page

# ---------- Home ----------

if page == "Home":
    left, right = st.columns([1.08, 0.92], gap="large", vertical_alignment="center")
    with left:
        st.caption("BUSINESS MANAGEMENT  •  CA PRACTICE WORKSPACE")
        st.title("Your Business. Your Accounts. One Connected Workspace.")
        st.write(
            "Simplify business operations and accounting workflows with NEMO Desk. "
            "Manage documents, billing, stock, bookkeeping and compliance through "
            "one connected platform."
        )
        a, b = st.columns(2)
        with a:
            if st.button("Explore Business Desk", type="primary", use_container_width=True):
                st.session_state.active_page = "Business Desk"
                st.rerun()
        with b:
            if st.button("Explore Audit Desk", use_container_width=True):
                st.session_state.active_page = "Audit Desk"
                st.rerun()
        st.caption("For shops, traders, business owners, Chartered Accountants and accounting firms.")

    with right:
        st.container(border=True)
        st.subheader("NEMO Desk workspace preview")
        st.caption("Illustrative interface preview — replace with verified product screenshots.")
        metric1, metric2, metric3 = st.columns(3)
        metric1.metric("Workspace", "Business")
        metric2.metric("Records", "Organised")
        metric3.metric("Review", "In control")
        st.divider()
        st.markdown("#### Connected workspaces")
        st.info("🏪  Business Desk  ·  Billing, documents, stock and records")
        st.success("📚  Audit Desk  ·  Client accounting and compliance workflows")
        st.caption("Use actual NEMO Desk screenshots here when they are available.")

    st.divider()
    section_heading(
        "Two desks. One platform.",
        "A clearer way for businesses and CAs to work together.",
        "Separate workspaces for each role, connected through business-controlled record sharing.",
    )
    c1, c2 = st.columns(2, gap="large")
    with c1:
        product_card(
            "Business Desk",
            "Run Your Business Smarter.",
            "Manage everyday business operations in one place.",
            [
                "Billing and business documents",
                "Purchase and sales bill reading",
                "Stock and inventory management",
                "Payments and receivables",
                "Business records and reports",
                "Connect with your Chartered Accountant",
            ],
            "Explore Business Desk",
            "home_business",
        )
    with c2:
        product_card(
            "Audit Desk",
            "Manage Your CA Practice Better.",
            "Organise client accounting, compliance and audit workflows.",
            [
                "Client management",
                "Bookkeeping and GST workflows",
                "Bank and TDS checks",
                "Financial reports and audit activities",
                "Document management",
                "Connected Business Desk records",
            ],
            "Explore Audit Desk",
            "home_audit",
        )

    st.divider()
    section_heading(
        "A simple, consistent workflow",
        "Speak. Upload. Review. Approve.",
        "NEMO Desk is designed to make everyday work easier while keeping people in control of decisions.",
    )
    steps = st.columns(4, gap="medium")
    step_data = [
        ("01", "Speak or Type", "Give instructions in English or Tamil.", "🎙️"),
        ("02", "Upload", "Add bills, documents and other records.", "📄"),
        ("03", "Review", "Check extracted information alongside the original document.", "🔎"),
        ("04", "Decide", "Approve, hold or reject before proceeding.", "✓"),
    ]
    for col, data in zip(steps, step_data):
        with col:
            workflow_step(data[0], data[1], data[2], data[3])

    st.divider()
    section_heading(
        "Connected business and CA workflow",
        "Your Business and Your CA, Connected.",
        "Businesses can share relevant purchase bills, sales bills and bank statements with their Chartered Accountant. The CA can work with organised client records through Audit Desk.",
    )
    flow = st.columns([1, 0.35, 1, 0.35, 1], vertical_alignment="center")
    with flow[0]:
        st.container(border=True)
        st.markdown("### 🏪 Business Desk")
        st.caption("Business records")
    with flow[1]:
        st.markdown("## →")
    with flow[2]:
        st.container(border=True)
        st.markdown("### 🔐 Secure sharing")
        st.caption("Business-controlled access")
    with flow[3]:
        st.markdown("## →")
    with flow[4]:
        st.container(border=True)
        st.markdown("### 📚 Audit Desk")
        st.caption("CA workspace")
    st.caption("Sharing permissions should be controlled by the business user and disconnectable when the relevant feature is implemented.")

    st.divider()
    section_heading("Why NEMO Desk", "Work with more clarity.")
    benefits = st.columns(4)
    benefit_data = [
        ("One Workspace", "Bring important business and accounting workflows together."),
        ("Bilingual Interaction", "Speak or work in English and Tamil."),
        ("Human Review", "Check information before approving."),
        ("Connected Workflows", "Make collaboration between businesses and CAs easier."),
    ]
    for col, (title, body) in zip(benefits, benefit_data):
        with col:
            with st.container(border=True):
                st.subheader(title)
                st.write(body)

    st.divider()
    st.container(border=True)
    st.title("Make Your Everyday Work Simpler with NEMO Desk.")
    st.write(
        "Whether you run a business or manage an accounting practice, "
        "NEMO Desk brings your workflows together."
    )
    cta1, cta2 = st.columns(2)
    with cta1:
        st.link_button("Get Started", APP_REGISTER_URL, type="primary", use_container_width=True)
    with cta2:
        if st.button("Contact Us", use_container_width=True):
            st.session_state.active_page = "Contact"
            st.rerun()

# ---------- Business Desk destination ----------

elif page == "Business Desk":
    st.caption("NEMO DESK / BUSINESS DESK")
    st.title("Run Your Business Smarter.")
    st.write("A workspace concept for shops, traders and business owners.")
    st.info(
        "This is a product introduction page. Only describe or enable workflows "
        "that are implemented in the connected Business Desk application."
    )
    st.subheader("Everyday business workflows")
    cols = st.columns(3)
    for col, title, detail in zip(
        cols,
        ["Billing & documents", "Stock & inventory", "Payments & records"],
        [
            "Keep sales and purchase documents organised.",
            "Review stock and inventory information.",
            "Track business records, payments and receivables.",
        ],
    ):
        with col:
            with st.container(border=True):
                st.subheader(title)
                st.write(detail)
    st.subheader("Work with your Chartered Accountant")
    st.write("Share selected records through controlled access when the integration is available.")
    st.link_button("Open Business Desk", APP_LOGIN_URL, type="primary")

# ---------- Audit Desk destination ----------

elif page == "Audit Desk":
    st.caption("NEMO DESK / AUDIT DESK")
    st.title("Manage Your CA Practice Better.")
    st.write("A workspace concept for Chartered Accountants and accounting firms.")
    st.info(
        "This is a product introduction page. Only describe or enable workflows "
        "that are implemented in the connected Audit Desk application."
    )
    st.subheader("Accounting practice workflows")
    cols = st.columns(3)
    for col, title, detail in zip(
        cols,
        ["Client management", "Bookkeeping & GST", "Reports & audit"],
        [
            "Organise client information and records.",
            "Support bookkeeping and GST review workflows.",
            "Keep financial reports and audit activities organised.",
        ],
    ):
        with col:
            with st.container(border=True):
                st.subheader(title)
                st.write(detail)
    st.subheader("Connected client records")
    st.write("Work with business-shared records through permissions controlled by the business.")
    st.link_button("Open Audit Desk", APP_LOGIN_URL, type="primary")

# ---------- Features ----------

elif page == "Features":
    st.caption("NEMO DESK / FEATURES")
    st.title("One simple way to work.")
    st.write("A common, intuitive interface for business and accounting workflows.")
    feature_rows = [
        ("Speak or Type", "Give instructions in English or Tamil."),
        ("Upload", "Add bills, documents and other records."),
        ("Review", "Check extracted information alongside the original document."),
        ("Decide", "Approve, hold or reject before proceeding."),
        ("Connected Workflows", "Support collaboration between businesses and their CAs."),
        ("Human Review", "Keep people involved before important actions are approved."),
    ]
    for title, body in feature_rows:
        with st.container(border=True):
            st.subheader(title)
            st.write(body)
elif page == "Login":
    st.caption("NEMO DESK / LOGIN")
    st.title("Welcome Back.")
    st.write("Sign-in functionality is under development.")
    st.info("Your secure login system is not connected yet.")
    if st.button("Back to Home"):
        st.session_state.active_page = "Home"
        st.rerun()
        
# ---------- Contact ----------

elif page == "Contact":
    st.caption("NEMO DESK / CONTACT")
    st.title("Let's talk about your workflow.")
    st.write("Send an enquiry to the NEMO Desk team.")
    show_contact_form()
    st.caption(f"Contact email: {CONTACT_EMAIL}")

# ---------- Footer ----------

st.divider()
footer1, footer2, footer3 = st.columns([2, 1, 1])
with footer1:
    st.markdown("### 🟦 NEMO DESK")
    st.write("One platform connecting businesses and their accountants.")
with footer2:
    st.markdown("**Explore**")
    if st.button("Business Desk", key="footer_business"):
        st.session_state.active_page = "Business Desk"
        st.rerun()
    if st.button("Audit Desk", key="footer_audit"):
        st.session_state.active_page = "Audit Desk"
        st.rerun()
    if st.button("Login", key="footer_login"):
        st.link_button("Continue to login", APP_LOGIN_URL)
with footer3:
    st.markdown("**Information**")
    st.write("Privacy Policy · Terms and Conditions")
    st.write(f"Contact: {CONTACT_EMAIL}")

st.caption(
    f"© {datetime.now().year} NEMO DESK™ by NEMO TECHNOLOGIES PVT LTD. "
    "All Rights Reserved."
)
st.caption(
    "Prototype note: replace placeholder URLs and contact details with verified destinations. "
    "Add production authentication, database, consent-based analytics, security controls, "
    "privacy/terms pages and tested integrations before public launch."
)
