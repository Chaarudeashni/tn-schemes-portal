
import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu

from database import db
from utils.excel_handler import export_schemes_to_excel, generate_sample_template, read_uploaded_excel
from utils.helper import go_to

CATEGORY_OPTIONS = ["Women", "Student", "Farmer", "Health", "Education", "Employment",
                     "Housing", "Senior Citizen", "Differently Abled", "Others"]
DEPARTMENT_OPTIONS = ["Social Welfare", "Education", "Health", "Agriculture", "Housing",
                       "Labour", "Rural Development"]
DISTRICT_OPTIONS = ["All Tamil Nadu", "Chennai", "Coimbatore", "Madurai", "Tiruchirappalli",
                     "Salem", "Tirunelveli", "Erode", "Vellore", "Thanjavur", "Coastal Districts"]
GENDER_OPTIONS = ["All", "Male", "Female"]
OCCUPATION_OPTIONS = ["All", "Student", "Farmer", "Employee", "Self Employed", "Unemployed"]
COMMUNITY_OPTIONS = ["All", "OC", "BC", "MBC", "SC", "ST"]
DISABILITY_OPTIONS = ["All", "Yes", "No"]
MARITAL_OPTIONS = ["All", "Married", "Unmarried"]
STATUS_OPTIONS = ["Applications Open", "Closing Soon", "Closed"]

def _scheme_form(existing: dict = None, form_key: str = "add_scheme_form"):
    e = existing or {}
    with st.form(form_key, clear_on_submit=False):
        col1, col2 = st.columns(2)
        with col1:
            name = st.text_input("Scheme Name", value=e.get("name", ""))
            category = st.selectbox("Category", CATEGORY_OPTIONS,
                                     index=CATEGORY_OPTIONS.index(e["category"]) if e.get("category") in CATEGORY_OPTIONS else 0)
            department = st.selectbox("Department", DEPARTMENT_OPTIONS,
                                       index=DEPARTMENT_OPTIONS.index(e["department"]) if e.get("department") in DEPARTMENT_OPTIONS else 0)
            district = st.selectbox("District", DISTRICT_OPTIONS,
                                     index=DISTRICT_OPTIONS.index(e["district"]) if e.get("district") in DISTRICT_OPTIONS else 0)
            status = st.selectbox("Status", STATUS_OPTIONS,
                                   index=STATUS_OPTIONS.index(e["status"]) if e.get("status") in STATUS_OPTIONS else 0)
            gender = st.selectbox("Gender", GENDER_OPTIONS,
                                   index=GENDER_OPTIONS.index(e["gender"]) if e.get("gender") in GENDER_OPTIONS else 0)
            occupation = st.selectbox("Occupation", OCCUPATION_OPTIONS,
                                       index=OCCUPATION_OPTIONS.index(e["occupation"]) if e.get("occupation") in OCCUPATION_OPTIONS else 0)
        with col2:
            community = st.selectbox("Community", COMMUNITY_OPTIONS,
                                      index=COMMUNITY_OPTIONS.index(e["community"]) if e.get("community") in COMMUNITY_OPTIONS else 0)
            disability = st.selectbox("Disability", DISABILITY_OPTIONS,
                                       index=DISABILITY_OPTIONS.index(e["disability"]) if e.get("disability") in DISABILITY_OPTIONS else 0)
            marital_status = st.selectbox("Marital Status", MARITAL_OPTIONS,
                                           index=MARITAL_OPTIONS.index(e["marital_status"]) if e.get("marital_status") in MARITAL_OPTIONS else 0)
            min_age = st.number_input("Minimum Age", 0, 120, value=int(e.get("min_age", 18)))
            max_age = st.number_input("Maximum Age", 0, 120, value=int(e.get("max_age", 60)))
            annual_income_limit = st.number_input("Maximum Annual Income (Rs.)", 0, 999999999,
                                                    value=int(e.get("annual_income_limit", 200000)))
            deadline = st.text_input("Deadline (YYYY-MM-DD)", value=e.get("deadline", ""))

        description = st.text_area("Description", value=e.get("description", ""))
        benefits = st.text_area("Benefits", value=e.get("benefits", ""))
        documents = st.text_area("Required Documents (comma separated)", value=e.get("documents", ""))
        official_link = st.text_input("Official Website Link", value=e.get("official_link", ""))

        submitted = st.form_submit_button("Save Scheme", use_container_width=True)

    if not submitted:
        return None

    if not name.strip():
        st.error("Scheme Name is required.")
        return None

    return {
        "name": name.strip(), "category": category, "department": department,
        "description": description, "min_age": min_age, "max_age": max_age,
        "gender": gender, "occupation": occupation, "annual_income_limit": annual_income_limit,
        "community": community, "disability": disability, "marital_status": marital_status,
        "district": district, "status": status, "benefits": benefits, "documents": documents,
        "deadline": deadline, "official_link": official_link,
    }

def _render_stats():
    stats = db.get_stats()
    cols = st.columns(5)
    labels = [
        ("Total Schemes", stats["total"], ""),
        ("Women Schemes", stats["women"], ""),
        ("Student Schemes", stats["student"], ""),
        ("Farmer Schemes", stats["farmer"], ""),
        ("Health Schemes", stats["health"], ""),
    ]
    for col, (label, value, icon) in zip(cols, labels):
        with col:
            st.markdown(
                f"""<div class="tn-stat-card">
                        <div style="font-size:1.6rem;">{icon}</div>
                        <div class="tn-stat-number">{value}</div>
                        <div class="tn-stat-label">{label}</div>
                    </div>""",
                unsafe_allow_html=True,
            )

def _render_charts(df: pd.DataFrame):
    if df.empty:
        st.info("No scheme data available yet to chart.")
        return
    c1, c2, c3 = st.columns(3)
    with c1:
        fig = px.pie(df, names="category", title="Category Distribution", hole=0.4)
        st.plotly_chart(fig, use_container_width=True)
    with c2:
        fig = px.bar(df["department"].value_counts().reset_index(),
                      x="department", y="count", title="Department Distribution",
                      labels={"department": "Department", "count": "Schemes"})
        st.plotly_chart(fig, use_container_width=True)
    with c3:
        fig = px.pie(df, names="status", title="Status Distribution", hole=0.4)
        st.plotly_chart(fig, use_container_width=True)

def render():
    st.markdown(
        f"""
        <div class="tn-header-banner">
            <h1>Admin Dashboard</h1>
            <p>Welcome, {st.session_state.admin_name or 'Administrator'} — manage Tamil Nadu Government Schemes</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    top_col1, top_col2 = st.columns([5, 1])
    with top_col2:
        if st.button("Logout", use_container_width=True):
            st.session_state.admin_logged_in = False
            st.session_state.admin_name = None
            go_to("landing")
            st.rerun()

    _render_stats()
    st.write("")

    selected = option_menu(
        menu_title=None,
        options=["Overview", "Manage Schemes", "Add Scheme", "Import / Export"],
        icons=["bar-chart", "list-task", "plus-circle", "file-earmark-excel"],
        orientation="horizontal",
    )

    df = db.get_all_schemes()

    if selected == "Overview":
        st.subheader("Scheme Analytics")
        _render_charts(df)

    elif selected == "Manage Schemes":
        st.subheader("All Schemes")
        if df.empty:
            st.info("No schemes found. Add one from the 'Add Scheme' tab.")
        else:
            search_txt = st.text_input("Filter by name")
            view_df = df[df["name"].str.contains(search_txt, case=False, na=False)] if search_txt else df

            for _, row in view_df.iterrows():
                with st.expander(f"{row['name']} • {row['category']} • {row['status']}"):
                    st.write(f"**Department:** {row['department']} | **District:** {row['district']}")
                    st.write(f"**Description:** {row['description']}")
                    st.write(f"**Benefits:** {row['benefits']}")
                    edit_col, del_col = st.columns(2)

                    with edit_col:
                        if st.button("Edit", key=f"edit_btn_{row['id']}"):
                            st.session_state[f"editing_{row['id']}"] = True

                    with del_col:
                        if st.button("Delete", key=f"del_btn_{row['id']}"):
                            db.delete_scheme(int(row["id"]))
                            st.success("Scheme deleted.")
                            st.rerun()

                    if st.session_state.get(f"editing_{row['id']}"):
                        st.markdown("---")
                        st.markdown("**Update Scheme**")
                        updated = _scheme_form(existing=row.to_dict(), form_key=f"edit_form_{row['id']}")
                        if updated:
                            db.update_scheme(int(row["id"]), updated)
                            st.session_state[f"editing_{row['id']}"] = False
                            st.success("Scheme updated successfully.")
                            st.rerun()

    elif selected == "Add Scheme":
        st.subheader("Add New Scheme")
        new_data = _scheme_form(form_key="new_scheme_form")
        if new_data:
            db.add_scheme(new_data)
            st.success(f"Scheme '{new_data['name']}' added successfully!")
            st.rerun()

    elif selected == "Import / Export":
        st.subheader("Import Schemes from Excel")
        st.download_button(
            "Download Sample Template",
            data=generate_sample_template(),
            file_name="scheme_import_template.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
        uploaded = st.file_uploader("Upload an Excel file (.xlsx) matching the template columns", type=["xlsx"])
        if uploaded is not None:
            try:
                import_df = read_uploaded_excel(uploaded)
                st.dataframe(import_df, use_container_width=True)
                if st.button("Confirm Import"):
                    count = db.bulk_insert_schemes(import_df)
                    st.success(f"Successfully imported {count} scheme(s).")
                    st.rerun()
            except Exception as exc:
                st.error(f"Import failed: {exc}")

        st.markdown("---")
        st.subheader("Export All Schemes to Excel")
        if df.empty:
            st.info("No schemes to export yet.")
        else:
            st.download_button(
                "Export Schemes as Excel",
                data=export_schemes_to_excel(df),
                file_name="tn_schemes_export.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
