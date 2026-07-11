
import streamlit as st
from database import db
from services.search_engine import search_schemes
from services.translator import t
from utils.helper import status_badge_color, category_badge_color, go_to, add_recently_viewed

def render():
    st.markdown(f"### {t('Search Schemes')}")

    df = db.get_all_schemes()
    if df.empty:
        st.info(t("No schemes available to search."))
        return

    with st.form("search_form"):
        c1, c2, c3 = st.columns(3)
        with c1:
            name = st.text_input(t("Scheme Name"))
            category = st.selectbox(t("Category"), ["All"] + sorted(df["category"].unique()))
            department = st.selectbox(t("Department"), ["All"] + sorted(df["department"].unique()))
        with c2:
            gender = st.selectbox(t("Gender"), ["All", "Male", "Female"])
            occupation = st.selectbox(t("Occupation"), ["All", "Student", "Farmer", "Employee", "Self Employed", "Unemployed"])
            community = st.selectbox(t("Community"), ["All", "OC", "BC", "MBC", "SC", "ST"])
        with c3:
            district = st.selectbox(t("District"), ["All"] + sorted([d for d in df["district"].unique() if d != "All Tamil Nadu"]))
            max_income = st.number_input(t("Maximum Annual Income (Rs.)"), min_value=0, value=0, step=10000)

        submitted = st.form_submit_button(f"{t('Search')}", use_container_width=True)

    results = search_schemes(
        df, name=name, category=category, department=department,
        gender=gender, occupation=occupation, community=community, district=district,
        max_income=max_income if max_income > 0 else None,
    )

    st.markdown(f"**{len(results)} {t('scheme(s) found')}**")

    for _, row in results.iterrows():
        st.markdown(
            f"""
            <div class="tn-card">
                <span class="tn-badge" style="background:{category_badge_color(row['category'])}">{row['category']}</span>
                <span class="tn-badge" style="background:{status_badge_color(row['status'])}">{row['status']}</span>
                <div class="tn-scheme-title">{row['name']}</div>
                <div class="tn-scheme-dept">{row['department']} &nbsp;|&nbsp; {row['district']}</div>
                <div class="tn-scheme-desc">{(row['description'] or '')[:150]}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button(t("View Details"), key=f"search_view_{row['id']}"):
            st.session_state.selected_scheme_id = int(row["id"])
            add_recently_viewed(int(row["id"]))
            go_to("scheme_details")
            st.rerun()
