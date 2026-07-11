
import os
import streamlit as st

from database import db

try:
    import google.generativeai as genai
    _GENAI_AVAILABLE = True
except ImportError:
    _GENAI_AVAILABLE = False

SYSTEM_PROMPT = (
    "You are the official AI Assistant for the Tamil Nadu Government Schemes "
    "Portal. You help citizens understand welfare schemes, eligibility rules, "
    "required documents, and the application process. Answer clearly and "
    "concisely in plain language. If you are not certain about a specific "
    "scheme's rules, advise the user to check the scheme's official website "
    "link on the portal. Do not invent scheme names or benefit amounts."
)

def _get_api_key():
    key = None
    try:
        key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        key = None
    return key or os.environ.get("GEMINI_API_KEY")

def _call_gemini(user_message: str, history: list) -> str:
    api_key = _get_api_key()
    if not api_key:
        return (
            "The AI Assistant's Gemini API key is not configured yet. "
            "Please ask the portal administrator to set the GEMINI_API_KEY "
            "in Streamlit secrets. In the meantime, please check the FAQ "
            "or browse schemes using Search."
        )

    if not _GENAI_AVAILABLE:
        return "The google-generativeai package is not installed. Please run: pip install google-generativeai"

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=SYSTEM_PROMPT,
        )

        chat_history = []
        for turn in history[-10:]:
            role = "user" if turn["role"] == "user" else "model"
            chat_history.append({"role": role, "parts": [turn["content"]]})

        chat = model.start_chat(history=chat_history)
        response = chat.send_message(user_message)
        return response.text
    except Exception as exc:
        return f"Sorry, I could not reach the AI service right now ({exc}). Please try again shortly."

def get_assistant_reply(user_message: str, history: list) -> str:
    faq_answer = db.search_faq(user_message)
    if faq_answer:
        return faq_answer
    return _call_gemini(user_message, history)
