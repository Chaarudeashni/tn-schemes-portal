
import streamlit as st
from database import db
from utils.helper import go_to

def render():
    st.markdown(
        """
        <div class="tn-header-banner">
            <h1>Administrator Login</h1>
            <p>Authorized personnel only</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_a, col_b, col_c = st.columns([1, 2, 1])
    with col_b:
        st.markdown("<div class='tn-card'>", unsafe_allow_html=True)
        with st.form("admin_login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)

        if submitted:
            if not username or not password:
                st.error("Please enter both username and password.")
            else:
                admin = db.verify_admin(username.strip(), password)
                if admin:
                    st.session_state.admin_logged_in = True
                    st.session_state.admin_name = admin["name"]
                    go_to("admin_dashboard")
                    st.success(f"Welcome, {admin['name']}!")
                    st.rerun()
                else:
                    st.error("Invalid username or password.")

        st.caption("Default demo credentials — username: `admin`, password: `Admin@123`")
        st.markdown("</div>", unsafe_allow_html=True)

        if st.button("Back to Landing Page"):
            go_to("landing")
            st.rerun()
