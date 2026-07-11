
import streamlit as st
from database import db
from services.eligibility_engine import check_eligibility
from services.translator import t
from utils.helper import status_badge_color, category_badge_color, go_to, add_recently_viewed

DISTRICTS = ["Chennai", "Coimbatore", "Madurai", "Tiruchirappalli", "Salem",
             "Tirunelveli", "Erode", "Vellore", "Thanjavur", "Coastal Districts"]

def render():
    st.markdown(f"### {t('Eligibility Checker')}")
    st.caption(t("Fill in your details below to see which schemes you are eligible for."))

    with st.form("eligibility_form"):
        c1, c2 = st.columns(2)
        with c1:
            age = st.number_input(t("Age"), min_value=0, max_value=120, value=25)
            gender = st.selectbox(t("Gender"), ["Male", "Female"])
            occupation = st.selectbox(t("Occupation"), ["Student", "Farmer", "Employee", "Self Employed", "Unemployed"])
            community = st.selectbox(t("Community"), ["OC", "BC", "MBC", "SC", "ST"])
        with c2:
            income = st.number_input(t("Annual Income (Rs.)"), min_value=0, value=100000, step=5000)
            disability = st.selectbox(t("Disability"), ["No", "Yes"])
            marital_status = st.selectbox(t("Marital Status"), ["Unmarried", "Married"])
            district = st.selectbox(t("District"), DISTRICTS)

        submitted = st.form_submit_button(f"{t('Check Eligibility')}", use_container_width=True)

    if not submitted:
        return

    df = db.get_all_schemes()
    if df.empty:
        st.info(t("No schemes available to check against."))
        return

    results = check_eligibility(
        df, age=age, gender=gender, occupation=occupation, community=community,
        income=income, disability=disability, marital_status=marital_status, district=district,
    )

    eligible_count = sum(1 for r in results if r["eligible"])
    st.markdown(f"### {eligible_count} / {len(results)} {t('schemes matched')}")

    tab1, tab2 = st.tabs([f"{t('Eligible')} ({eligible_count})", f"{t('Not Eligible')} ({len(results) - eligible_count})"])

    with tab1:
        eligible_results = [r for r in results if r["eligible"]]
        if not eligible_results:
            st.info(t("No schemes matched your profile. Try the Not Eligible tab to see why."))
        for r in eligible_results:
            scheme = r["scheme"]
            st.markdown(
                f"""
                <div class="tn-card">
                    <span class="tn-badge" style="background:{category_badge_color(scheme['category'])}">{scheme['category']}</span>
                    <span class="tn-badge" style="background:{status_badge_color(scheme['status'])}">{scheme['status']}</span>
                    <div class="tn-scheme-title">{scheme['name']}</div>
                    <div class="tn-scheme-dept">{scheme['department']}</div>
                    <div style="color:#1e8e3e; font-weight:600;">{r['reasons'][0]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(t("View Details"), key=f"elig_view_{scheme['id']}"):
                st.session_state.selected_scheme_id = int(scheme["id"])
                add_recently_viewed(int(scheme["id"]))
                go_to("scheme_details")
                st.rerun()

    with tab2:
        not_eligible = [r for r in results if not r["eligible"]]
        for r in not_eligible:
            scheme = r["scheme"]
            reasons_html = "<br>".join(f"• {reason}" for reason in r["reasons"])
            st.markdown(
                f"""
                <div class="tn-card" style="opacity:0.85;">
                    <span class="tn-badge" style="background:{category_badge_color(scheme['category'])}">{scheme['category']}</span>
                    <div class="tn-scheme-title">{scheme['name']}</div>
                    <div style="color:#d93025; font-size:0.88rem;">{reasons_html}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
