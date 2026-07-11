
import io
import pandas as pd

TEMPLATE_COLUMNS = [
    "name", "category", "department", "description", "min_age", "max_age",
    "gender", "occupation", "annual_income_limit", "community", "disability",
    "marital_status", "district", "status", "benefits", "documents",
    "deadline", "official_link",
]

def export_schemes_to_excel(df: pd.DataFrame) -> bytes:
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
        df.to_excel(writer, index=False, sheet_name="Schemes")
        workbook = writer.book
        worksheet = writer.sheets["Schemes"]
        header_format = workbook.add_format(
            {"bold": True, "bg_color": "#0F3F91", "font_color": "white", "border": 1}
        )
        for col_num, col_name in enumerate(df.columns):
            worksheet.write(0, col_num, col_name, header_format)
            worksheet.set_column(col_num, col_num, max(15, len(col_name) + 4))
    buffer.seek(0)
    return buffer.getvalue()

def generate_sample_template() -> bytes:
    sample_row = {
        "name": "Sample Scheme Name",
        "category": "Student",
        "department": "Education",
        "description": "Short description of the scheme",
        "min_age": 18,
        "max_age": 30,
        "gender": "All",
        "occupation": "Student",
        "annual_income_limit": 200000,
        "community": "All",
        "disability": "All",
        "marital_status": "All",
        "district": "All Tamil Nadu",
        "status": "Applications Open",
        "benefits": "Describe the benefits here",
        "documents": "Aadhaar Card, Income Certificate",
        "deadline": "2026-12-31",
        "official_link": "https://www.tn.gov.in",
    }
    df = pd.DataFrame([sample_row], columns=TEMPLATE_COLUMNS)
    return export_schemes_to_excel(df)

def read_uploaded_excel(uploaded_file) -> pd.DataFrame:
    df = pd.read_excel(uploaded_file)
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    missing = [c for c in TEMPLATE_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(
            "Uploaded file is missing required column(s): " + ", ".join(missing)
        )

    df = df[TEMPLATE_COLUMNS].fillna("")
    return df
