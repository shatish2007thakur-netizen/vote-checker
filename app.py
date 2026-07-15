import streamlit as st
from datetime import date

# Page setup
st.set_page_config(page_title="Universal Vote Checker", page_icon="🗳️", layout="centered")

st.title("🗳️ Voter Eligibility Checker (India & Nepal)")
st.markdown("---")

# Country Selection - New Feature!
country = st.radio(
    "🌍 Select your Country / देश छान्नुहोस्:",
    options=["India (भारत)", "Nepal (नेपाल)"],
    horizontal=True
)

# Country-wise configuration
if country == "India (भारत)":
    state_label = "📍 Select your State / Union Territory:"
    states_info = {
        "Delhi": "https://ceodelhi.gov.in/",
        "Maharashtra": "https://ceo.maharashtra.gov.in/",
        "Uttar Pradesh": "https://ceouttarpradesh.nic.in/",
        "Bihar": "https://ceobihar.nic.in/",
        "Other State / National Portal": "https://www.nvsp.in/"
    }
    min_voting_age = 18
    doc_info = "* **Documents Needed:** Passport size photo, Age proof (Birth certificate/Class 10th), Address proof (Aadhaar Card/Electricity bill)."
    portal_text = "National Voters' Service Portal (NVSP)"
else:
    # Nepal specific configuration
    state_label = "📍 Select your Province / प्रदेश छान्नुहोस्:"
    states_info = {
        "Koshi Province (कोशी प्रदेश)": "https://election.gov.np/",
        "Madhesh Province (मधेस प्रदेश)": "https://election.gov.np/",
        "Bagmati Province (बागमती प्रदेश)": "https://election.gov.np/",
        "Gandaki Province (गण्डकी प्रदेश)": "https://election.gov.np/",
        "Lumbini Province (लुम्बिनी प्रदेश)": "https://election.gov.np/",
        "Karnali Province (कर्णाली प्रदेश)": "https://election.gov.np/",
        "Sudurpashchim Province (सुदूरपश्चिम प्रदेश)": "https://election.gov.np/"
    }
    min_voting_age = 18
    doc_info = "* **आवश्यक कागजातहरू (Documents):** Nepali Citizenship Certificate (नेपाली नागरिकताको प्रमाणपत्र) is strictly mandatory for Voter ID registration."
    portal_text = "Election Commission of Nepal (निर्वाचन आयोग)"

# Dropdown menu according to selected country
selected_zone = st.selectbox(state_label, options=list(states_info.keys()))

# Date Input (Calendar)
st.subheader("📅 Enter your Date of Birth / जन्ममिति")
dob = st.date_input(
    "Choose DOB / जन्ममिति छान्नुहोस्:",
    min_value=date(1900, 1, 1),
    max_value=date.today(),
    value=date(2000, 1, 1)
)

st.markdown("---")

# Action Button
if st.button("Check Eligibility / योग्यता जाँच गर्नुहोस्", type="primary", use_container_width=True):
    today = date.today()
    
    # Age Calculation
    age = today.year - dob.year
    if (today.month, today.day) < (dob.month, dob.day):
        age -= 1

    if age >= min_voting_age:
        if country == "India (भारत)":
            st.success(f"### 🎉 Age: {age} Years \n\n**You are eligible to vote!** 🗳️")
            st.info(f"🔗 **Next Step:** Visit [{selected_zone} Portal]({states_info[selected_zone]}) to register.")
        else:
            st.success(f"### 🎉 उमेर: {age} वर्ष \n\n**तपाईं मतदान गर्न योग्य हुनुहुन्छ! (Eligible to vote!)** 🗳️")
            st.info(f"🔗 **अर्को चरण (Next Step):** मतदाता नामावलीमा नाम दर्ता गर्न [{portal_text}]({states_info[selected_zone]}) को वेबसाइटमा जानुहोस्।")
    
    else:
        # Countdown Calculation
        eligible_date = date(dob.year + min_voting_age, dob.month, dob.day)
        if dob.month == 2 and dob.day == 29:
            try:
                eligible_date = date(dob.year + min_voting_age, 2, 29)
            except ValueError:
                eligible_date = date(dob.year + min_voting_age, 2, 28)

        days_remaining = (eligible_date - today).days
        
        if country == "India (भारत)":
            st.error(f"### ❌ Age: {age} Years \n\n**You are not eligible to vote yet.**")
            st.warning(f"⏳ You will turn 18 on **{eligible_date.strftime('%d %B %Y')}**.\n\n**{days_remaining} days** remaining!")
        else:
            st.error(f"### ❌ उमेर: {age} वर्ष \n\n**तपाईं अझै मतदान गर्न योग्य हुनुहुन्न।**")
            st.warning(f"⏳ तपाईं **{eligible_date.strftime('%Y-%m-%d')}** मा १८ वर्ष पुग्नुहुनेछ।\n\nअब मात्र **{days_remaining} दिन** बाँकी छ!")

# Info box at bottom
st.markdown("---")
with st.expander("ℹ️ Rules & Information / थप जानकारी"):
    st.write(f"* **Minimum Age:** Must be {min_voting_age} years old.")
    st.write(doc_info)