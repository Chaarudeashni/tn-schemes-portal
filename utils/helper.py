
import io
import streamlit as st
from fpdf import FPDF

STATUS_COLORS = {
    "Applications Open": "#1e8e3e",
    "Closing Soon": "#e8a33d",
    "Closed": "#d93025",
}

CATEGORY_COLORS = {
    "Women": "#d63384",
    "Student": "#0d6efd",
    "Farmer": "#198754",
    "Health": "#dc3545",
    "Education": "#6610f2",
    "Employment": "#fd7e14",
    "Housing": "#20c997",
    "Senior Citizen": "#6c757d",
    "Differently Abled": "#0dcaf0",
    "Others": "#495057",
}

def status_badge_color(status: str) -> str:
    return STATUS_COLORS.get(status, "#6c757d")

def category_badge_color(category: str) -> str:
    return CATEGORY_COLORS.get(category, "#495057")

def init_session_state() -> None:
    defaults = {
        "page": "landing",
        "language": "en",
        "admin_logged_in": False,
        "admin_name": None,
        "applicant_mode": False,
        "selected_scheme_id": None,
        "bookmarks": [],
        "recently_viewed": [],
        "chat_history": [],
        "dark_mode": False,
        "sidebar_choice": "Home",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def go_to(page: str) -> None:
    st.session_state.page = page

def add_recently_viewed(scheme_id: int) -> None:
    rv = st.session_state.recently_viewed
    if scheme_id in rv:
        rv.remove(scheme_id)
    rv.insert(0, scheme_id)
    st.session_state.recently_viewed = rv[:5]

def toggle_bookmark(scheme_id: int) -> None:
    bm = st.session_state.bookmarks
    if scheme_id in bm:
        bm.remove(scheme_id)
    else:
        bm.append(scheme_id)
    st.session_state.bookmarks = bm

def generate_scheme_pdf(scheme: dict) -> bytes:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(15, 63, 145)
    pdf.multi_cell(0, 10, "Government of Tamil Nadu - Scheme Details")
    pdf.ln(2)

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(0, 0, 0)
    pdf.multi_cell(0, 8, scheme["name"])
    pdf.ln(2)

    fields = [
        ("Category", scheme.get("category")),
        ("Department", scheme.get("department")),
        ("Status", scheme.get("status")),
        ("District", scheme.get("district")),
        ("Deadline", scheme.get("deadline")),
    ]

    pdf.set_font("Helvetica", "", 11)
    for label, value in fields:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_x(pdf.l_margin)
        pdf.cell(40, 8, f"{label}:", new_x="RIGHT", new_y="TOP")
        pdf.set_font("Helvetica", "", 11)
        pdf.multi_cell(0, 8, str(value or "-"), new_x="LMARGIN", new_y="NEXT")

    def section(title, content):
        pdf.ln(3)
        pdf.set_font("Helvetica", "B", 12)
        pdf.set_text_color(15, 63, 145)
        pdf.cell(0, 8, title, ln=True)
        pdf.set_font("Helvetica", "", 11)
        pdf.set_text_color(0, 0, 0)
        pdf.multi_cell(0, 7, str(content or "-"))

    section("Description", scheme.get("description"))
    section("Eligibility Criteria",
             f"Age: {scheme.get('min_age')} - {scheme.get('max_age')} | "
             f"Gender: {scheme.get('gender')} | Occupation: {scheme.get('occupation')} | "
             f"Community: {scheme.get('community')} | "
             f"Max Annual Income: Rs. {scheme.get('annual_income_limit')}")
    section("Benefits", scheme.get("benefits"))
    section("Required Documents", scheme.get("documents"))
    section("Official Website", scheme.get("official_link"))

    return bytes(pdf.output(dest="S"))
