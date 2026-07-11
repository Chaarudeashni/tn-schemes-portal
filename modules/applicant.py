
import streamlit as st
from streamlit_option_menu import option_menu

from modules import home, search, eligibility, scheme_details, assistant, about, contact
from utils.helper import go_to
from services.translator import t

MENU_ITEMS = ["Home", "Search", "Eligibility Checker", "AI Assistant", "About", "Contact", "Logout"]
MENU_ICONS = ["house", "search", "check2-circle", "robot", "info-circle", "telephone", "box-arrow-right"]

PAGE_FOR_MENU = {
    "Home": "home",
    "Search": "search",
    "Eligibility Checker": "eligibility",
    "AI Assistant": "assistant",
    "About": "about",
    "Contact": "contact",
}

def render():
    with st.sidebar:
        st.markdown("## TN Schemes Portal")

        lang = st.selectbox(
            "Language",
            ["English", "தமிழ்"],
            index=0 if st.session_state.language == "en" else 1,
            key="applicant_lang_select",
        )
        st.session_state.language = "en" if lang == "English" else "ta"

        dark = st.toggle("Dark Mode", value=st.session_state.dark_mode)
        st.session_state.dark_mode = dark

        translated_labels = [t(item) if item != "Logout" else t("Logout") for item in MENU_ITEMS]

        current_page = st.session_state.page
        default_menu_label = {v: k for k, v in PAGE_FOR_MENU.items()}.get(current_page, "Home")
        default_index = MENU_ITEMS.index(default_menu_label) if default_menu_label in MENU_ITEMS else 0

        choice = option_menu(
            menu_title=None,
            options=translated_labels,
            icons=MENU_ICONS,
            default_index=default_index,
        )
        choice_index = translated_labels.index(choice)
        canonical_choice = MENU_ITEMS[choice_index]

        if st.session_state.bookmarks:
            st.markdown("---")
            st.caption(f"{t('Bookmarked Schemes')}: {len(st.session_state.bookmarks)}")

    if canonical_choice == "Logout":
        st.session_state.applicant_mode = False
        go_to("landing")
        st.rerun()
        return

    last_choice = st.session_state.get("_last_sidebar_choice")
    if canonical_choice != last_choice:
        go_to(PAGE_FOR_MENU[canonical_choice])
    st.session_state._last_sidebar_choice = canonical_choice

    page = st.session_state.page
    if page == "scheme_details":
        scheme_details.render()
    elif page == "search":
        search.render()
    elif page == "eligibility":
        eligibility.render()
    elif page == "assistant":
        assistant.render()
    elif page == "about":
        about.render()
    elif page == "contact":
        contact.render()
    else:
        home.render()
