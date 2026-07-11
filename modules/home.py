
import streamlit as st
from database import db
from utils.helper import status_badge_color, category_badge_color, go_to, add_recently_viewed
from services.translator import t
from utils.helper import status_badge_color, category_badge_color, go_to, add_recently_viewed
def _scheme_card(row):
    st.markdown(
        f"""
        <div class="tn-card">
            <span class="tn-badge" style="background:{category_badge_color(row['category'])}">{row['category']}</span>
            <span class="tn-badge" style="background:{status_badge_color(row['status'])}">{row['status']}</span>
            <div class="tn-scheme-title">{row['name']}</div>
            <div class="tn-scheme-dept">{row['department']}</div>
            <div class="tn-scheme-desc">{(row['description'] or '')[:130]}{'...' if len(row['description'] or '') > 130 else ''}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button(t("View Details"), key=f"home_view_{row['id']}", use_container_width=True):
        st.session_state.selected_scheme_id = int(row["id"])
        add_recently_viewed(int(row["id"]))
        go_to("scheme_details")
        st.rerun()

def render():
    if st.button(f"{t('Back to Landing')}"):
        st.session_state.applicant_mode = False
        go_to("landing")
        st.rerun()

    st.markdown(f"### {t('Welcome to the Tamil Nadu Government Schemes Portal')}")
    st.caption(t("Browse welfare schemes available for citizens of Tamil Nadu."))

    stats = db.get_stats()
    cols = st.columns(5)
    labels = [
        (t("Total Schemes"), stats["total"], ""),
        (t("Women"), stats["women"], ""),
        (t("Students"), stats["student"], ""),
        (t("Farmers"), stats["farmer"], ""),
        (t("Health"), stats["health"], ""),
    ]
    for col, (label, value, icon) in zip(cols, labels):
        with col:
            st.markdown(
                f"""<div class="tn-stat-card">
                        <div style="font-size:1.5rem;">{icon}</div>
                        <div class="tn-stat-number">{value}</div>
                        <div class="tn-stat-label">{label}</div>
                    </div>""",
                unsafe_allow_html=True,
            )

    st.write("")

    if st.session_state.recently_viewed:
        with st.expander(f"{t('Recently Viewed Schemes')}"):
            df_all = db.get_all_schemes()
            for sid in st.session_state.recently_viewed:
                match = df_all[df_all["id"] == sid]
                if not match.empty:
                    st.write("• " + match.iloc[0]["name"])

    st.markdown(f"#### {t('Available Schemes')}")
    df = db.get_all_schemes()

    if df.empty:
        st.info(t("No schemes are available right now. Please check back later."))
        return

    district_filter = st.selectbox(
        t("Quick Filter — District"),
        ["All Tamil Nadu"] + sorted([d for d in df["district"].unique() if d != "All Tamil Nadu"]),
    )
    view_df = df if district_filter == "All Tamil Nadu" else df[df["district"].isin([district_filter, "All Tamil Nadu"])]

    cols_per_row = 3
    rows = [view_df.iloc[i:i + cols_per_row] for i in range(0, len(view_df), cols_per_row)]
    for chunk in rows:
        cols = st.columns(cols_per_row)
        for col, (_, row) in zip(cols, chunk.iterrows()):
            with col:
                _scheme_card(row)
