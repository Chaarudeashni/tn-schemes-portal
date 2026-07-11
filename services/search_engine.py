
import pandas as pd

def search_schemes(
    df: pd.DataFrame,
    name: str = "",
    category: str = "All",
    department: str = "All",
    gender: str = "All",
    occupation: str = "All",
    community: str = "All",
    district: str = "All",
    max_income: int = None,
) -> pd.DataFrame:
    result = df.copy()

    if name:
        result = result[result["name"].str.contains(name, case=False, na=False)]

    if category and category != "All":
        result = result[result["category"] == category]

    if department and department != "All":
        result = result[result["department"] == department]

    if gender and gender != "All":
        result = result[result["gender"].isin([gender, "All"])]

    if occupation and occupation != "All":
        result = result[result["occupation"].isin([occupation, "All"])]

    if community and community != "All":
        result = result[result["community"].isin([community, "All"])]

    if district and district != "All":
        result = result[result["district"].isin([district, "All Tamil Nadu"])]

    if max_income is not None and max_income > 0:
        result = result[result["annual_income_limit"] >= max_income]

    return result.reset_index(drop=True)
