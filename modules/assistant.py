
import streamlit as st
from services.ai_service import get_assistant_reply
from services.translator import t

def render():
    st.markdown(f"### {t('AI Assistant')}")
    st.caption(t("Ask me anything about Tamil Nadu Government schemes, eligibility, or documents."))

    col1, col2 = st.columns([5, 1])
    with col2:
        if st.button(f"{t('Clear Chat')}", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.chat_history:
            css_class = "tn-chat-user" if msg["role"] == "user" else "tn-chat-bot"
            align = "flex-end" if msg["role"] == "user" else "flex-start"
            st.markdown(
                f"""<div style="display:flex; justify-content:{align};">
                        <div class="{css_class}">{msg['content']}</div>
                    </div>""",
                unsafe_allow_html=True,
            )

    user_input = st.chat_input(t("Type your question here..."))
    if user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.spinner(t("Thinking...")):
            reply = get_assistant_reply(user_input, st.session_state.chat_history)
        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        st.rerun()

    if not st.session_state.chat_history:
        st.info(
            t("Try asking: \"How do I apply for a scheme?\" or \"What documents "
              "do I need for a marriage assistance scheme?\"")
        )
