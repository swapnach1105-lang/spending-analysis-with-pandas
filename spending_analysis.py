import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("spending.csv")

# Clean data
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

df["Date"] = pd.to_datetime(df["Date"])
df["Amount"] = pd.to_numeric(df["Amount"])

# Save cleaned data
df.to_csv("cleaned_spending.csv", index=False)

# Monthly spending analysis
df["Month"] = df["Date"].dt.strftime("%B")

monthly = df.groupby("Month")["Amount"].sum()

monthly.plot(kind="bar", title="Monthly Spending Analysis")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.tight_layout()
plt.savefig("monthly_spending.png")
plt.show()

# Category-wise analysis
category = df.groupby("Category")["Amount"].sum()

category.plot(kind="pie", autopct="%1.1f%%",
              title="Category-wise Spending")
plt.ylabel("")
plt.tight_layout()
plt.savefig("category_spending.png")
plt.show()

print("Spending analysis completed successfully!")
print(df)