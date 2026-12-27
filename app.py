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
st.markdown("""
<style>
    .stApp {
        background-color: #F7F4EA;
        color: #263A32;
    }

    h1, h2, h3, h4 {
        color: #173D32 !important;
    }

    [data-testid="stHeader"] {
        background-color: #F7F4EA;
    }

    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF;
        border-color: #E5E0D2;
        border-radius: 14px;
    }

    .stButton > button {
        background-color: #173D32;
        color: #FFFFFF;
        border: 1px solid #B89A55;
        border-radius: 9px;
    }

    .stButton > button:hover {
        background-color: #245746;
        color: #FFFFFF;
        border-color: #B89A55;
    }

    input, textarea {
        background-color: #EAF2F7 !important;
        border-radius: 8px !important;
    }

    [data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1px solid #E5E0D2;
        border-radius: 10px;
        padding: 12px;
    }
</style>
""", unsafe_allow_html=True)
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

st.markdown("""
<style>
.nemo-header {
    background-color: #173D32;
    padding: 18px 24px;
    border-radius: 12px;
    border-bottom: 4px solid #B89A55;
    margin-bottom: 12px;
}

.nemo-logo {
    color: #F7F4EA;
    font-family: Arial, sans-serif;
    font-size: 26pt;
    font-weight: 800;
    line-height: 1;
    white-space: nowrap;
}

.nemo-logo span {
    font-size: 15pt;
    font-weight: 600;
}

.nemo-tagline {
    color: #F7F4EA;
    font-size: 11pt;
    margin-top: 7px;
}
</style>

<div class="nemo-header">
    <div class="nemo-logo">NEMO<span> DESK</span></div>
    <div class="nemo-tagline">One connected workspace</div>
</div>
""", unsafe_allow_html=True)

st.divider()

page = st.session_state.active_page

# ---------- Home ----------

if page == "Home":
    left, right = st.columns([1.08, 0.92], gap="large", vertical_alignment="center")
    with left:
        st.caption("BUSINESS MANAGEMENT  •  CA PRACTICE WORKSPACE")
        st.title("Your Business. One Powerful Operating System.")
        st.write(
            "NEMO Desk is a connected Business Operating System "
            "designed to bring everyday business operations, billing, "
            "inventory, documents, records and accounting workflows "
            "together in one organised workspace."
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
        

        
        st.markdown("""
<style>
.nemo-green-card {
    background-color: #173D32;
    border: 1px solid #B89A55;
    border-radius: 12px;
    padding: 18px;
    min-height: 175px;
    color: #F7F4EA;
}
.nemo-green-card h4 {
    color: #F7F4EA !important;
    font-size: 17px;
    margin-top: 0;
}
.nemo-green-card p {
    color: #F7F4EA;
    font-size: 14px;
    line-height: 1.5;
}
.nemo-os-heading {
    background: #173D32;
    border-bottom: 3px solid #B89A55;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 14px;
}
.nemo-os-heading h3,
.nemo-os-heading p {
    color: #F7F4EA !important;
}
</style>

<div class="nemo-os-heading">
    <h3>Your Business Operating System</h3>
    <p>One connected workspace to manage daily business operations, records and decisions.</p>
</div>
""", unsafe_allow_html=True)

        preview1, preview2, preview3 = st.columns(3)

        with preview1:
            st.markdown("""
<div class="nemo-green-card">
    <h4>Business Operations</h4>
    <p>Manage daily activities, billing, purchases, sales, stock and business workflows.</p>
</div>
""", unsafe_allow_html=True)

        with preview2:
            st.markdown("""
<div class="nemo-green-card">
    <h4>Organised Records</h4>
    <p>Keep business documents, bills and important records organised in one workspace.</p>
</div>
""", unsafe_allow_html=True)

        with preview3:
            st.markdown("""
<div class="nemo-green-card">
    <h4>Review & Control</h4>
    <p>Review information, monitor workflows and keep important decisions under human control.</p>
</div>
""", unsafe_allow_html=True)

        
        st.markdown("#### Connected workspaces")
        st.info("🏪 Business Desk · Billing, documents, stock and records")
        st.success("📚 Audit Desk · Client accounting and compliance workflows")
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
    flow = st.columns([1, 0.25, 1, 0.25, 1], vertical_alignment="center")

    with flow[0]:
        st.markdown("""
<div style="background:#173D32; color:#F7F4EA; padding:20px; border-radius:12px; border-bottom:3px solid #B89A55; text-align:center;">
    <h3 style="color:#F7F4EA;">🏪 Business Desk</h3>
    <p>Business records and operations</p>
</div>
""", unsafe_allow_html=True)
        if st.button("Know More", key="flow_business", use_container_width=True):
            st.session_state.selected_product = "Business Desk"
            st.session_state.active_page = "Inquiry Form"
            st.rerun()

    with flow[1]:
        st.markdown("## →")

    with flow[2]:
        st.markdown("""
<div style="background:#173D32; color:#F7F4EA; padding:20px; border-radius:12px; border-bottom:3px solid #B89A55; text-align:center;">
    <h3 style="color:#F7F4EA;">🔐 Secure Sharing</h3>
    <p>Business-controlled access</p>
</div>
""", unsafe_allow_html=True)
        if st.button("Know More", key="flow_sharing", use_container_width=True):
            st.session_state.selected_product = "Secure Sharing"
            st.session_state.active_page = "Inquiry Form"
            st.rerun()

    with flow[3]:
        st.markdown("## →")

    with flow[4]:
        st.markdown("""
<div style="background:#173D32; color:#F7F4EA; padding:20px; border-radius:12px; border-bottom:3px solid #B89A55; text-align:center;">
    <h3 style="color:#F7F4EA;">📚 Audit Desk</h3>
    <p>CA workspace</p>
</div>
""", unsafe_allow_html=True)
        if st.button("Know More", key="flow_audit", use_container_width=True):
            st.session_state.selected_product = "Audit Desk"
            st.session_state.active_page = "Inquiry Form"
            st.rerun()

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
    if st.button("← Back to Home"):
       st.session_state.active_page = "Home"
       st.rerun()
    st.caption("NEMO DESK / BUSINESS DESK")
    st.title("Business Desk Enquiry")
    st.write("Tell us about your business and how NEMO Desk can help.")

    with st.form("business_enquiry_form"):
        enquiry_type = "Business Desk"
        name = st.text_input("Full Name")
        company = st.text_input("Business / Company Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        message = st.text_area("Your Requirements")

        submitted = st.form_submit_button("Submit Enquiry")

        if submitted:
            if name and email and message:
                st.success("Your Business Desk enquiry is ready.")
            else:
                st.warning("Please enter your name, email address and requirements.")
elif page == "Inquiry Form":
    if st.button("← Back to Home"):
        st.session_state.active_page = "Home"
        st.rerun()

    st.caption("NEMO DESK / INQUIRY")
    st.markdown(
        "<script>window.parent.scrollTo(0, 0);</script>",
        unsafe_allow_html=True
     )
    st.title("Inquiry Form")
    st.write("Tell us about your requirements and how NEMO Desk can help.")

    selected_area = st.session_state.get("selected_product") or "General Inquiry"
    st.write(f"**Enquiry about:** {selected_area}")

    with st.form("general_inquiry_form"):
        name = st.text_input("Full Name")
        company = st.text_input("Business / Company Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        message = st.text_area("Your Requirements")

        submitted = st.form_submit_button("Submit Inquiry")

        if submitted:
            if name.strip() and email.strip() and message.strip():
                st.success("Your inquiry details are ready.")
            else:
                st.warning("Please enter your name, email address and requirements.")

# ---------- Audit Desk destination ----------


elif page == "Audit Desk":
    if st.button("← Back to Home"):
       st.session_state.active_page = "Home"
       st.rerun()
    st.caption("NEMO DESK / AUDIT DESK")
    st.title("Audit Desk Enquiry")
    st.write("Tell us about your CA practice and how NEMO Desk can help.")

    with st.form("audit_enquiry_form"):
        enquiry_type = "Audit Desk"
        name = st.text_input("Full Name")
        company = st.text_input("CA Firm / Company Name")
        email = st.text_input("Email Address")
        phone = st.text_input("Phone Number")
        message = st.text_area("Your Requirements")

        submitted = st.form_submit_button("Submit Enquiry")

        if submitted:
            if name and email and message:
                st.success("Your Audit Desk enquiry is ready.")
            else:
                st.warning("Please enter your name, email address and requirements.")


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
    st.write("")
with footer3:
    st.markdown("**Information**")
    st.write("Privacy Policy · Terms and Conditions")
    st.write(f"Contact: {CONTACT_EMAIL}")
st.caption(
    "© 2026 JSSS SERVICES LLC. All Rights Reserved."
)
st.caption("Designed by Kanseka Balaji.")
