from pathlib import Path
import pandas as pd

from audit_engine import (
    load_data,
    get_summary,
    get_fraud_counts,
    get_employee_analysis,
    get_branch_analysis,
    get_payment_analysis
)


# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "data" / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "audit_investigation_report.xlsx"


def add_investigation_reasons(df):
    """Add a readable explanation for every suspicious transaction."""

    result = df.copy()

    def find_reasons(row):
        reasons = []

        if row["High_Value"]:
            reasons.append("Amount exceeds Rs. 100,000")

        if row["Suspicious_Hour"]:
            reasons.append("Transaction occurred before 6 AM")

        if row["Large_Refund"]:
            reasons.append("Refund is at least 80% of transaction amount")

        return "; ".join(reasons) if reasons else "No listed indicator"

    result["Investigation_Reasons"] = result.apply(
        find_reasons, axis=1
    )

    return result


def generate_excel_report():

    print("Loading audit data...")

    df = load_data()

    # 1. Calculate audit summary
    summary = get_summary(df)
    fraud_counts = get_fraud_counts(df)

    summary.update(fraud_counts)

    summary_df = pd.DataFrame(
        list(summary.items()),
        columns=["Audit Metric", "Value"]
    )

    # 2. Select transactions under review
    suspicious_df = df[
        df["Audit_Status"] == "Review"
    ].copy()

    # 3. Select high-risk transactions
    high_risk_df = df[
        df["Fraud_Score"] >= 2
    ].copy()

    # 4. Add investigation reasons
    suspicious_df = add_investigation_reasons(suspicious_df)
    high_risk_df = add_investigation_reasons(high_risk_df)

    # 5. Generate analysis reports
    employee_df = get_employee_analysis(df)
    branch_df = get_branch_analysis(df)
    payment_df = get_payment_analysis(df)

    # 6. Export everything into one Excel workbook
    with pd.ExcelWriter(
        OUTPUT_FILE,
        engine="openpyxl"
    ) as writer:

        summary_df.to_excel(
            writer,
            sheet_name="Audit_Summary",
            index=False
        )

        suspicious_df.to_excel(
            writer,
            sheet_name="Suspicious_Transactions",
            index=False
        )

        high_risk_df.to_excel(
            writer,
            sheet_name="High_Risk_Transactions",
            index=False
        )

        employee_df.to_excel(
            writer,
            sheet_name="Employee_Analysis",
            index=False
        )

        branch_df.to_excel(
            writer,
            sheet_name="Branch_Analysis",
            index=False
        )

        payment_df.to_excel(
            writer,
            sheet_name="Payment_Analysis",
            index=False
        )

        suspicious_df[
            [
                "Transaction_ID",
                "Employee_ID",
                "Branch_ID",
                "Amount",
                "Refund_Amount",
                "Fraud_Score",
                "Investigation_Reasons"
            ]
        ].to_excel(
            writer,
            sheet_name="Investigation_Reasons",
            index=False
        )

        # Improve workbook readability
        for worksheet in writer.sheets.values():

            worksheet.freeze_panes = "A2"
            worksheet.auto_filter.ref = worksheet.dimensions

            for column_cells in worksheet.columns:

                max_length = 0
                column_letter = column_cells[0].column_letter

                for cell in column_cells:
                    if cell.value is not None:
                        max_length = max(
                            max_length,
                            len(str(cell.value))
                        )

                worksheet.column_dimensions[
                    column_letter
                ].width = min(max_length + 3, 45)

    print("\nExcel report generated successfully!")
    print("File location:", OUTPUT_FILE)
    print("Suspicious transactions:", len(suspicious_df))
    print("High-risk transactions:", len(high_risk_df))


if __name__ == "__main__":
    generate_excel_report()