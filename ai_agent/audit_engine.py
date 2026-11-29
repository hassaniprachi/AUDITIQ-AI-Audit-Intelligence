
import pandas as pd
from pathlib import Path

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Location of cleaned transaction data
DATA_PATH = BASE_DIR / "data" / "cleaned" / "transactions_cleaned.csv"


def load_data():
    """Load and prepare the cleaned transaction dataset."""

    df = pd.read_csv(DATA_PATH)

    # Convert numeric columns
    numeric_columns = [
        "Amount",
        "Refund_Amount",
        "Fraud_Score",
        "Year",
        "Month",
        "Day",
        "Hour"
    ]

    for column in numeric_columns:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Convert date column
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # Ensure audit status is text
    df["Audit_Status"] = df["Audit_Status"].astype(str)

    return df


def get_summary(df):
    """Calculate important audit KPIs."""

    total_transactions = len(df)

    review_df = df[df["Audit_Status"] == "Review"]

    total_review = len(review_df)
    normal_transactions = total_transactions - total_review

    total_amount = df["Amount"].sum()
    review_amount = review_df["Amount"].sum()

    total_refund = df["Refund_Amount"].sum()
    review_refund = review_df["Refund_Amount"].sum()

    return {
        "Total Transactions": total_transactions,
        "Transactions Under Review": total_review,
        "Normal Transactions": normal_transactions,
        "Review Percentage": round(
            total_review / total_transactions * 100, 2
        ) if total_transactions else 0,
        "Total Transaction Amount": round(total_amount, 2),
        "Amount Under Review": round(review_amount, 2),
        "Review Amount Percentage": round(
            review_amount / total_amount * 100, 2
        ) if total_amount else 0,
        "Total Refund Amount": round(total_refund, 2),
        "Refund Amount Under Review": round(review_refund, 2),
        "Review Refund Percentage": round(
            review_refund / total_refund * 100, 2
        ) if total_refund else 0
    }


def get_fraud_counts(df):
    """Count transactions matching each fraud indicator."""

    return {
        "High Value Transactions":
            int(df["High_Value"].fillna(False).astype(bool).sum()),

        "Suspicious Hour Transactions":
            int(df["Suspicious_Hour"].fillna(False).astype(bool).sum()),

        "Large Refund Transactions":
            int(df["Large_Refund"].fillna(False).astype(bool).sum()),

        "Transactions with Fraud Score 3":
            int((df["Fraud_Score"] == 3).sum())
    }


def filter_transactions(
    df,
    audit_status=None,
    fraud_score=None,
    employee_id=None,
    branch_id=None,
    payment_method=None,
    transaction_type=None,
    high_value=None,
    suspicious_hour=None,
    large_refund=None,
    min_amount=None,
    min_refund=None
):
    """Filter transactions using auditor-selected conditions."""

    result = df.copy()

    if audit_status:
        result = result[
            result["Audit_Status"].str.lower() == audit_status.lower()
        ]

    if fraud_score is not None:
        result = result[result["Fraud_Score"] == fraud_score]

    if employee_id:
        result = result[
            result["Employee_ID"].astype(str).str.upper()
            == employee_id.upper()
        ]

    if branch_id:
        result = result[
            result["Branch_ID"].astype(str).str.upper()
            == branch_id.upper()
        ]

    if payment_method:
        result = result[
            result["Payment_Method"].str.lower()
            == payment_method.lower()
        ]

    if transaction_type:
        result = result[
            result["Transaction_Type"].str.lower()
            == transaction_type.lower()
        ]

    if high_value is not None:
        result = result[result["High_Value"] == high_value]

    if suspicious_hour is not None:
        result = result[result["Suspicious_Hour"] == suspicious_hour]

    if large_refund is not None:
        result = result[result["Large_Refund"] == large_refund]

    if min_amount is not None:
        result = result[result["Amount"] >= min_amount]

    if min_refund is not None:
        result = result[result["Refund_Amount"] >= min_refund]

    return result


def get_transaction_details(df, transaction_id):
    """Find and explain a particular transaction."""

    result = df[
        df["Transaction_ID"].astype(str).str.upper()
        == str(transaction_id).upper()
    ]

    if result.empty:
        return None

    record = result.iloc[0].to_dict()

    reasons = []

    if record["High_Value"]:
        reasons.append("Transaction amount exceeds ₹100,000")

    if record["Suspicious_Hour"]:
        reasons.append("Transaction occurred before 6 AM")

    if record["Large_Refund"]:
        reasons.append("Refund is at least 80% of transaction amount")

    record["Investigation Reasons"] = reasons

    return record


def get_employee_analysis(df):
    """Calculate review rates for employees."""

    result = df.groupby("Employee_ID").agg(
        Total_Transactions=("Transaction_ID", "count"),
        Review_Transactions=("Audit_Status",
                             lambda x: (x == "Review").sum()),
        Total_Amount=("Amount", "sum"),
        Review_Amount=("Amount",
                       lambda x: x[df.loc[x.index, "Audit_Status"]
                                   == "Review"].sum())
    ).reset_index()

    result["Review_Rate_Percentage"] = (
        result["Review_Transactions"]
        / result["Total_Transactions"] * 100
    ).round(2)

    return result.sort_values(
        "Review_Rate_Percentage", ascending=False
    )


def get_branch_analysis(df):
    """Calculate review rates for branches."""

    result = df.groupby("Branch_ID").agg(
        Total_Transactions=("Transaction_ID", "count"),
        Review_Transactions=("Audit_Status",
                             lambda x: (x == "Review").sum())
    ).reset_index()

    result["Review_Rate_Percentage"] = (
        result["Review_Transactions"]
        / result["Total_Transactions"] * 100
    ).round(2)

    return result.sort_values(
        "Review_Rate_Percentage", ascending=False
    )


def get_payment_analysis(df):
    """Analyse review transactions by payment method."""

    result = df.groupby("Payment_Method").agg(
        Total_Transactions=("Transaction_ID", "count"),
        Review_Transactions=("Audit_Status",
                             lambda x: (x == "Review").sum())
    ).reset_index()

    result["Review_Rate_Percentage"] = (
        result["Review_Transactions"]
        / result["Total_Transactions"] * 100
    ).round(2)

    return result.sort_values(
        "Review_Rate_Percentage", ascending=False
    )


if __name__ == "__main__":

    print("Loading audit dataset...")

    df = load_data()

    print("\nDataset loaded successfully!")
    print("Dataset shape:", df.shape)

    print("\nAUDIT SUMMARY")
    for key, value in get_summary(df).items():
        print(f"{key}: {value}")

    print("\nFRAUD INDICATORS")
    for key, value in get_fraud_counts(df).items():
        print(f"{key}: {value}")

    print("\nTOP 10 EMPLOYEES BY REVIEW RATE")
    print(get_employee_analysis(df).head(10).to_string(index=False))

    print("\nTOP 10 BRANCHES BY REVIEW RATE")
    print(get_branch_analysis(df).head(10).to_string(index=False))
