import streamlit as st
from datetime import date

# ---------------------------------------------------------
# Ramadan Connect - MVP
# Python + Streamlit
# ---------------------------------------------------------

st.set_page_config(
    page_title="Ramadan Connect",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
    html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
    .stApp { background: #f7f8f5; }
    .hero {
        background: linear-gradient(120deg, #102d2b 0%, #1d5148 58%, #b88b48 150%);
        padding: 2.2rem 2.4rem; border-radius: 22px; color: white;
        margin-bottom: 1.3rem;
    }
    .hero h1 { font-family: 'Playfair Display', serif; font-size: 2.7rem; margin: 0; color: white; }
    .hero p { color: #e6eee8; font-size: 1.05rem; max-width: 760px; }
    .small-label { color: #d8c08f; text-transform: uppercase; letter-spacing: 2px; font-size: .75rem; font-weight: 700; }
    .metric-card {
        background: white; border: 1px solid #e7e9e3; border-radius: 16px;
        padding: 1rem 1.2rem; min-height: 112px;
    }
    .metric-number { color: #17483f; font-size: 1.8rem; font-weight: 700; }
    .metric-label { color: #64716a; font-size: .9rem; }
    .info-card {
        background: white; border: 1px solid #e7e9e3; border-radius: 16px;
        padding: 1.1rem; height: 100%;
    }
    .info-card h3 { color: #17483f; font-size: 1.1rem; margin-bottom: .35rem; }
    .info-card p { color: #64716a; font-size: .92rem; }
    div.stButton > button[kind="primary"] {
        background: #1c594d; border: 0; border-radius: 10px;
    }
    div.stButton > button[kind="primary"]:hover { background: #123e36; }
    footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Session data (temporary demo storage) ----------
if "help_requests" not in st.session_state:
    st.session_state.help_requests = [
        {
            "type": "Iftar meals",
            "quantity": 10,
            "area": "Model Town",
            "details": "Meals needed for students staying in a hostel.",
            "date": str(date.today()),
            "status": "Open",
        },
        {
            "type": "Grocery package",
            "quantity": 1,
            "area": "Johar Town",
            "details": "A family needs basic grocery support.",
            "date": str(date.today()),
            "status": "Open",
        },
    ]

if "meal_offers" not in st.session_state:
    st.session_state.meal_offers = [
        {
            "provider": "Community Kitchen",
            "quantity": 20,
            "area": "Gulberg",
            "pickup": "Before Iftar",
            "details": "Home-cooked Iftar boxes.",
        }
    ]

if "volunteers" not in st.session_state:
    st.session_state.volunteers = []

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🌙 Ramadan Connect")
    st.caption("A little help can make a big difference.")
    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "Request Help",
            "Share a Meal",
            "Volunteer",
            "Community Board",
            "About",
        ],
    )
    st.divider()
    st.caption("Made to bring communities closer during Ramadan.")
    st.caption("MVP demonstration • Version 1.0")

# ---------- Helpers ----------
def metric_card(number, label):
    st.markdown(
        f'<div class="metric-card"><div class="metric-number">{number}</div>'
        f'<div class="metric-label">{label}</div></div>',
        unsafe_allow_html=True,
    )

def safe_text(value):
    """Basic HTML escaping before showing user-submitted text."""
    return (
        str(value)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#x27;")
    )

# ---------- Home ----------
if page == "Home":
    st.markdown(
        """
        <div class="hero">
            <div class="small-label">Together, we make Ramadan meaningful</div>
            <h1>Ramadan Connect 🌙</h1>
            <p>A community platform where people can request support, share meals,
            and volunteer to make Ramadan a little easier for everyone.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    requests_count = len(st.session_state.help_requests)
    offers_count = len(st.session_state.meal_offers)
    volunteers_count = len(st.session_state.volunteers)

    c1, c2, c3 = st.columns(3)
    with c1:
        metric_card(requests_count, "Community help requests")
    with c2:
        metric_card(offers_count, "Meal offers")
    with c3:
        metric_card(volunteers_count, "Volunteer registrations")

    st.write("")
    st.subheader("How can you make a difference?")
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            '<div class="info-card"><h3>🤝 Request Support</h3>'
            '<p>Let the community know if you or someone you know needs food or essential supplies.</p></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            '<div class="info-card"><h3>🍲 Share a Meal</h3>'
            '<p>Offer extra Iftar meals and help connect them with people through trusted local partners.</p></div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            '<div class="info-card"><h3>💚 Volunteer</h3>'
            '<p>Give your time to help organize, prepare or distribute community support.</p></div>',
            unsafe_allow_html=True,
        )

    st.write("")
    st.info(
        "Community safety: This is a prototype. Requests and offers are not verified, "
        "and the app does not arrange deliveries or payments. Do not submit private "
        "addresses, identity documents, passwords or sensitive personal information."
    )

# ---------- Request Help ----------
elif page == "Request Help":
    st.title("🤝 Request Ramadan Support")
    st.write("Share what kind of assistance is needed. Please do not include sensitive personal details.")

    with st.form("help_request_form", clear_on_submit=True):
        help_type = st.selectbox(
            "What support is needed?",
            ["Iftar meals", "Sehri meals", "Grocery package", "Essential supplies", "Other"],
        )
        quantity = st.number_input("Quantity (meals or packages)", min_value=1, max_value=500, value=1)
        area = st.text_input("Area or neighbourhood", placeholder="e.g. Model Town, Lahore")
        details = st.text_area("Additional information", placeholder="Briefly explain the need...")
        needed_date = st.date_input("Date support is needed", value=date.today())
        consent = st.checkbox("I confirm that this request is shared honestly and contains no private information.")

        submitted = st.form_submit_button("Submit Request", type="primary")

        if submitted:
            if not area.strip() or not details.strip():
                st.error("Please enter an area and a short description.")
            elif not consent:
                st.warning("Please confirm the statement before submitting.")
            else:
                st.session_state.help_requests.insert(
                    0,
                    {
                        "type": help_type,
                        "quantity": int(quantity),
                        "area": area.strip(),
                        "details": details.strip(),
                        "date": str(needed_date),
                        "status": "Pending review",
                    },
                )
                st.success("Your request has been added to this demo's community board.")

# ---------- Share a Meal ----------
elif page == "Share a Meal":
    st.title("🍲 Share an Iftar or Sehri Meal")
    st.write("Offer meals for coordination through a community organization or trusted volunteer.")

    with st.form("meal_offer_form", clear_on_submit=True):
        provider = st.text_input("Your name or organization", placeholder="e.g. Community Kitchen")
        quantity = st.number_input("Number of meals available", min_value=1, max_value=1000, value=10)
        area = st.text_input("Area or neighbourhood", placeholder="e.g. Gulberg, Lahore")
        pickup = st.selectbox("Availability", ["Before Iftar", "Sehri time", "Flexible - contact me"])
        details = st.text_area("Meal details", placeholder="Mention meal type and any relevant arrangements.")
        consent = st.checkbox("I agree not to publish private contact or recipient information.")

        submitted = st.form_submit_button("Publish Meal Offer", type="primary")

        if submitted:
            if not provider.strip() or not area.strip():
                st.error("Please enter a provider name and area.")
            elif not consent:
                st.warning("Please confirm the statement before publishing.")
            else:
                st.session_state.meal_offers.insert(
                    0,
                    {
                        "provider": provider.strip(),
                        "quantity": int(quantity),
                        "area": area.strip(),
                        "pickup": pickup,
                        "details": details.strip() or "No additional details provided.",
                    },
                )
                st.success("Your meal offer has been added to the demo board.")

# ---------- Volunteer ----------
elif page == "Volunteer":
    st.title("💚 Become a Volunteer")
    st.write("Offer your time and skills to support Ramadan community activities.")

    with st.form("volunteer_form", clear_on_submit=True):
        name = st.text_input("Name")
        area = st.text_input("Area or neighbourhood")
        skills = st.multiselect(
            "How would you like to help?",
            [
                "Food packing",
                "Meal distribution",
                "Event coordination",
                "Transport coordination",
                "Online awareness",
                "Other",
            ],
        )
        availability = st.selectbox("Availability", ["Weekdays", "Weekends", "Both", "Flexible"])
        consent = st.checkbox("I understand this is a demonstration and my registration is not sent to an organization.")

        submitted = st.form_submit_button("Register Interest", type="primary")

        if submitted:
            if not name.strip() or not area.strip() or not skills:
                st.error("Please enter your name, area and at least one volunteer activity.")
            elif not consent:
                st.warning("Please confirm the statement before registering.")
            else:
                st.session_state.volunteers.append(
                    {
                        "name": name.strip(),
                        "area": area.strip(),
                        "skills": ", ".join(skills),
                        "availability": availability,
                    }
                )
                st.success("Thank you! Your interest has been recorded in this demo.")

# ---------- Community Board ----------
elif page == "Community Board":
    st.title("📋 Community Board")
    st.write("Browse the sample and newly submitted requests and meal offers.")

    tab1, tab2, tab3 = st.tabs(["Help Requests", "Meal Offers", "Volunteers"])

    with tab1:
        st.subheader("People requesting support")
        if not st.session_state.help_requests:
            st.info("No requests have been submitted yet.")
        for item in st.session_state.help_requests:
            with st.container(border=True):
                st.markdown(f"**{safe_text(item['type'])}** · {safe_text(item['status'])}")
                st.write(f"📍 {safe_text(item['area'])}  |  Quantity: {item['quantity']}")
                st.write(safe_text(item["details"]))
                st.caption(f"Date: {safe_text(item['date'])}")

    with tab2:
        st.subheader("Available meal offers")
        if not st.session_state.meal_offers:
            st.info("No meal offers have been submitted yet.")
        for item in st.session_state.meal_offers:
            with st.container(border=True):
                st.markdown(f"**{safe_text(item['provider'])}**")
                st.write(f"📍 {safe_text(item['area'])}  |  Meals: {item['quantity']}")
                st.write(f"Availability: {safe_text(item['pickup'])}")
                st.write(safe_text(item["details"]))

    with tab3:
        st.subheader("Volunteer registrations")
        if not st.session_state.volunteers:
            st.info("No volunteers have registered in this session yet.")
        for item in st.session_state.volunteers:
            with st.container(border=True):
                st.markdown(f"**{safe_text(item['name'])}**")
                st.write(f"📍 {safe_text(item['area'])}")
                st.write(f"Skills: {safe_text(item['skills'])}")
                st.caption(f"Availability: {safe_text(item['availability'])}")

# ---------- About ----------
elif page == "About":
    st.title("🌙 About Ramadan Connect")
    st.markdown(
        """
        **Our mission:** Make it easier for communities to support one another during Ramadan.

        **Who is it for?**
        - People and families seeking food or essential support.
        - Individuals and restaurants willing to share meals.
        - Volunteers who want to contribute their time.
        - Community organizations coordinating local assistance.

        **Our values**
        - Dignity and privacy.
        - Community cooperation.
        - Transparency.
        - Responsible volunteering.
        """
    )
    st.warning(
        "This MVP is a prototype, not a verified aid service. Before a public launch, "
        "add user authentication, moderation, request verification, secure contact "
        "handling, persistent database storage and clear safeguarding procedures."
    )

st.divider()
st.caption("Ramadan Connect • Community begins with care 🌙")
