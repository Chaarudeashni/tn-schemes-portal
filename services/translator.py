
import streamlit as st

try:
    from deep_translator import GoogleTranslator
    _TRANSLATOR_AVAILABLE = True
except ImportError:
    _TRANSLATOR_AVAILABLE = False

def _cache() -> dict:
    if "_translation_cache" not in st.session_state:
        st.session_state._translation_cache = {}
    return st.session_state._translation_cache

def t(text: str) -> str:
    if not text:
        return text

    lang = st.session_state.get("language", "en")
    if lang == "en":
        return text

    cache = _cache()
    cache_key = (lang, text)
    if cache_key in cache:
        return cache[cache_key]

    if not _TRANSLATOR_AVAILABLE:
        return text

    try:
        translated = GoogleTranslator(source="en", target="ta").translate(text)
        cache[cache_key] = translated
        return translated
    except Exception:
        return text
