
import os
import streamlit as st

from utils.helper import init_session_state
from modules import landing, admin_login, admin_dashboard, applicant

st.set_page_config(
    page_title="Tamil Nadu Government Schemes Portal",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed",
)

def load_css():
    css_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "styles", "style.css")
    with open(css_path, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def apply_theme():
    theme = "dark" if st.session_state.get("dark_mode") else "light"
    st.markdown(
        f"""
        <script>
            document.documentElement.setAttribute('data-tn-theme', '{theme}');
        </script>
        """,
        unsafe_allow_html=True,
    )

def main():
    init_session_state()
    load_css()
    apply_theme()

    page = st.session_state.page

    if page == "landing":
        landing.render()
    elif page == "admin_login":
        admin_login.render()
    elif page == "admin_dashboard":
        if st.session_state.admin_logged_in:
            admin_dashboard.render()
        else:
            from utils.helper import go_to
            go_to("admin_login")
            st.rerun()
    else:
        if not st.session_state.applicant_mode:
            from utils.helper import go_to
            go_to("landing")
            st.rerun()
        else:
            applicant.render()

if __name__ == "__main__":
    main()
