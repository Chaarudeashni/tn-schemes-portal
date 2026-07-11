
import pandas as pd

def _matches(field_value: str, applicant_value: str) -> bool:
    if field_value is None or str(field_value).strip().lower() in ("all", ""):
        return True
    return str(field_value).strip().lower() == str(applicant_value).strip().lower()

def check_eligibility(
    df: pd.DataFrame,
    age: int,
    gender: str,
    occupation: str,
    community: str,
    income: int,
    disability: str,
    marital_status: str,
    district: str,
):
    results = []

    for _, row in df.iterrows():
        reasons = []

        if not (row["min_age"] <= age <= row["max_age"]):
            reasons.append(f"Age must be between {row['min_age']} and {row['max_age']}")

        if not _matches(row["gender"], gender):
            reasons.append(f"Scheme is restricted to gender: {row['gender']}")

        if not _matches(row["occupation"], occupation):
            reasons.append(f"Scheme requires occupation: {row['occupation']}")

        if not _matches(row["community"], community):
            reasons.append(f"Scheme is restricted to community: {row['community']}")

        if income > row["annual_income_limit"]:
            reasons.append(
                f"Annual income exceeds the limit of Rs. {row['annual_income_limit']}"
            )

        if not _matches(row["disability"], disability):
            reasons.append(f"Scheme requires disability status: {row['disability']}")

        if not _matches(row["marital_status"], marital_status):
            reasons.append(f"Scheme requires marital status: {row['marital_status']}")

        if row["district"] not in ("All Tamil Nadu",) and row["district"] != district:
            reasons.append(f"Scheme is only available in: {row['district']}")

        if row["status"] == "Closed":
            reasons.append("Applications for this scheme are currently closed")

        eligible = len(reasons) == 0
        results.append({
            "scheme": row.to_dict(),
            "eligible": eligible,
            "reasons": reasons if not eligible else ["Meets all eligibility criteria"],
        })

    results.sort(key=lambda r: r["eligible"], reverse=True)
    return results
