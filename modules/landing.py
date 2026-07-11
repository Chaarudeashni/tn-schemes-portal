
import streamlit as st
from utils.helper import go_to

def render():
    st.markdown(
        """
        <div class="tn-header-banner">
            <h1>Government of Tamil Nadu</h1>
            <p>Tamil Nadu Government Schemes Portal — Empowering Citizens Through Digital Services</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        "<div class='tn-notify'> Notice: New scholarship and welfare scheme "
        "applications are now open for the current cycle. Check eligibility below.</div>",
        unsafe_allow_html=True,
    )

    col_lang, _ = st.columns([1, 3])
    with col_lang:
        lang = st.selectbox(
            "Language / மொழி",
            options=["English", "தமிழ்"],
            index=0 if st.session_state.language == "en" else 1,
        )
        st.session_state.language = "en" if lang == "English" else "ta"

    st.write("")
    st.markdown("### Welcome — please choose how you'd like to continue")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown(
            """
            <div class="tn-portal-card">
                <h2> Applicant</h2>
                <p style="color:var(--tn-muted);">
                    Browse welfare schemes, check your eligibility, and chat with
                    our AI assistant. No login required.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Continue as Applicant ", use_container_width=True, key="landing_applicant_btn"):
            st.session_state.applicant_mode = True
            go_to("home")
            st.rerun()

    with col2:
        st.markdown(
            """
            <div class="tn-portal-card">
                <h2> Administrator</h2>
                <p style="color:var(--tn-muted);">
                    Manage schemes, view statistics, and import/export scheme
                    data. Authorized personnel only.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("Go to Admin Login ", use_container_width=True, key="landing_admin_btn"):
            go_to("admin_login")
            st.rerun()

    st.markdown(
        "<div class='tn-footer'>© Government of Tamil Nadu — This is a demonstration "
        "portal built for educational purposes.</div>",
        unsafe_allow_html=True,
    )
