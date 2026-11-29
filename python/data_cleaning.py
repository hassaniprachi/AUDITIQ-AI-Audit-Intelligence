print("PYTHON FILE IS RUNNING")
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/raw/transactions.csv")

print(df.head())

print("Shape:", df.shape)
print("Columns:", df.columns)
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

df = df.drop_duplicates()

print("\nShape after removing duplicates:")
print(df.shape)

df["Date"] = pd.to_datetime(df["Date"])
df["Time"] = pd.to_datetime(df["Time"], format="%H:%M:%S").dt.time

print("\nNegative Amounts:")
print((df["Amount"] < 0).sum())

print("\nZero Amounts:")
print((df["Amount"] == 0).sum())

print("\nNegative Refunds:")
print((df["Refund_Amount"] < 0).sum())

print("\nPayment Methods:")
print(df["Payment_Method"].value_counts())

print("\nTransaction Types:")
print(df["Transaction_Type"].value_counts())

print("\nTransaction Status:")
print(df["Status"].value_counts())

df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Hour"] = df["Time"].apply(lambda x: x.hour)

print("\nNew Features:")
print(df[["Date", "Time", "Year", "Month", "Day", "Hour"]].head())

df["High_Value"] = df["Amount"] > 100000
df["Suspicious_Hour"] = df["Hour"] < 6
df["Large_Refund"] = df["Refund_Amount"] >= df["Amount"] * 0.8
df["Duplicate_ID"] = df["Transaction_ID"].duplicated(keep=False)
print("\nFraud Detection Flags:")

print("High Value:", df["High_Value"].sum())
print("Suspicious Hour:", df["Suspicious_Hour"].sum())
print("Large Refund:", df["Large_Refund"].sum())
print("Duplicate ID:", df["Duplicate_ID"].sum())

df["Fraud_Score"] = (
    df["High_Value"].astype(int)
    + df["Suspicious_Hour"].astype(int)
    + df["Large_Refund"].astype(int)
)
df["Audit_Status"] = df["Fraud_Score"].apply(
    lambda x: "Review" if x >= 1 else "Normal"
)
print("\nAudit Status:")
print(df["Audit_Status"].value_counts())

print("\nFraud Score:")
print(df["Fraud_Score"].value_counts().sort_index())

print("\nReview Transactions by Branch:")
print(df[df["Audit_Status"] == "Review"]["Branch_ID"].value_counts().head(10))
print("\nReview Transactions by Employee:")
print(df[df["Audit_Status"] == "Review"]["Employee_ID"].value_counts().head(10))
print("\nReview Transactions by Payment Method:")
print(df[df["Audit_Status"] == "Review"]["Payment_Method"].value_counts())
print("\nReview Transactions by Transaction Type:")
print(df[df["Audit_Status"] == "Review"]["Transaction_Type"].value_counts())

plt.figure(figsize=(8, 5))

sns.countplot(x="Fraud_Score", data=df)

plt.title("Fraud Score Distribution")
plt.xlabel("Fraud Score")
plt.ylabel("Number of Transactions")

plt.show()

plt.figure(figsize=(8, 5))

sns.countplot(x="Audit_Status", data=df)

plt.title("Audit Status")
plt.xlabel("Status")
plt.ylabel("Number of Transactions")

plt.show()

print("\nReview Rate by Payment Method:")
payment_review_rate = df.groupby("Payment_Method")["Audit_Status"].apply(
    lambda x: (x == "Review").mean() * 100
)
print(payment_review_rate)

print("\nReview Rate by Transaction Type:")
transaction_review_rate = df.groupby("Transaction_Type")["Audit_Status"].apply(
    lambda x: (x == "Review").mean() * 100
)
print(transaction_review_rate)

print("\nReview Rate by Branch:")

branch_review_rate = df.groupby("Branch_ID")["Audit_Status"].apply(
    lambda x: (x == "Review").mean() * 100
)

print(branch_review_rate.sort_values(ascending=False))

print("\nFinancial Analysis:")

total_amount = df["Amount"].sum()
total_refund = df["Refund_Amount"].sum()
average_amount = df["Amount"].mean()

review_amount = df[df["Audit_Status"] == "Review"]["Amount"].sum()
review_refund = df[df["Audit_Status"] == "Review"]["Refund_Amount"].sum()

print("Total Transaction Amount:", total_amount)
print("Total Refund Amount:", total_refund)
print("Average Transaction Amount:", average_amount)
print("Amount in Transactions Under Review:", review_amount)
print("Refund Amount in Transactions Under Review:", review_refund)

print("\nAudit KPIs:")

review_transaction_percentage = (
    (df["Audit_Status"] == "Review").sum() / len(df)
) * 100

review_amount_percentage = (
    review_amount / total_amount
) * 100

review_refund_percentage = (
    review_refund / total_refund
) * 100

print("Review Transaction %:", review_transaction_percentage)
print("Review Amount %:", review_amount_percentage)
print("Review Refund %:", review_refund_percentage)

output_path = "data/cleaned/transactions_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File:", output_path)