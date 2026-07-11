import streamlit as st
from database import db
from services.translator import t
from utils.helper import status_badge_color, category_badge_color, go_to, toggle_bookmark, generate_scheme_pdf
def render():
    scheme_id = st.session_state.selected_scheme_id
    if not scheme_id:
        st.warning(t("No scheme selected."))
        if st.button(f"{t('Back to Home')}"):
            go_to("home")
            st.rerun()
        return
    scheme = db.get_scheme_by_id(scheme_id)
    if not scheme:
        st.error(t("This scheme could not be found. It may have been removed."))
        if st.button(f"{t('Back to Home')}"):
            go_to("home")
            st.rerun()
        return
    if st.button(f"{t('Back to Landing')}"):
        st.session_state.applicant_mode = False
        go_to("landing")
        st.rerun()
    st.markdown(
        f"""
        <div class="tn-header-banner">
            <span class="tn-badge" style="background:{category_badge_color(scheme['category'])}">{scheme['category']}</span>
            <span class="tn-badge" style="background:{status_badge_color(scheme['status'])}">{scheme['status']}</span>
            <h1 style="margin-top:10px;">{scheme['name']}</h1>
            <p>{scheme['department']} &nbsp;|&nbsp; {scheme['district']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    is_bookmarked = scheme_id in st.session_state.bookmarks
    bcol, pcol, _ = st.columns([1, 1, 3])
    with bcol:
        label = f"{t('Bookmarked')}" if is_bookmarked else f"{t('Bookmark')}"
        if st.button(label, use_container_width=True):
            toggle_bookmark(scheme_id)
            st.rerun()
    with pcol:
        st.download_button(
            f"{t('Download PDF')}",
            data=generate_scheme_pdf(scheme),
            file_name=f"{scheme['name'][:40].replace(' ', '_')}.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    st.markdown(f"#### {t('Description')}")
    st.write(scheme["description"] or t("No description provided."))
    st.markdown(f"#### {t('Eligibility Criteria')}")
    st.markdown(
        f"""
        - **{t('Age')}:** {scheme['min_age']} – {scheme['max_age']}
        - **{t('Gender')}:** {scheme['gender']}
        - **{t('Occupation')}:** {scheme['occupation']}
        - **{t('Community')}:** {scheme['community']}
        - **{t('Disability')}:** {scheme['disability']}
        - **{t('Marital Status')}:** {scheme['marital_status']}
        - **{t('Maximum Annual Income')}:** ₹{scheme['annual_income_limit']:,}
        """
    )
    st.markdown(f"#### {t('Benefits')}")
    st.write(scheme["benefits"] or t("Not specified."))

    st.markdown(f"#### {t('Required Documents')}")
    st.write(scheme["documents"] or t("Not specified."))

    st.markdown(f"#### {t('Deadline')}")
    st.write(scheme["deadline"] or t("Not specified."))

    st.write("")
    if scheme.get("official_link"):
        st.link_button(f"{t('Visit Official Website')}", scheme["official_link"], use_container_width=True)
