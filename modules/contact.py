
import streamlit as st
from services.translator import t

def render():
    st.markdown(f"### {t('Contact Us')}")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown(
            f"""
            <div class="tn-card">
                <h4>{t('Government of Tamil Nadu')}</h4>
                <p><b>{t('Email')}:</b> support@tnschemes.tn.gov.in</p>
                <p><b>{t('Phone')}:</b> 1800-425-1333 (Toll Free)</p>
                <p><b>{t('Official Website')}:</b> <a href="https://www.tn.gov.in" target="_blank">www.tn.gov.in</a></p>
                <p><b>{t('Address')}:</b> Secretariat, Fort St. George, Chennai - 600009, Tamil Nadu</p>
                <p><b>{t('Office Hours')}:</b> {t('Monday to Friday, 10:00 AM - 5:45 PM')}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(f"** {t('Location')}**")
        st.components.v1.iframe(
            "https://www.openstreetmap.org/export/embed.html?bbox=80.27%2C13.07%2C80.30%2C13.09&layer=mapnik&marker=13.0827%2C80.2707",
            height=300,
        )

    st.markdown("---")
    st.caption(t("For scheme-specific queries, please use the AI Assistant or contact the concerned department directly via the official website link on each scheme's detail page."))
