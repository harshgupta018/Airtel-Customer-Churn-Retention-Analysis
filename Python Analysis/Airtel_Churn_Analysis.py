
# AIRTEL-INSPIRED CUSTOMER CHURN ANALYSIS
# Libraries: NumPy, Pandas, Matplotlib ONLY

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD DATASET

print("\nCUSTOMER CHURN ANALYSIS")

df = pd.read_csv("WA_Fn-UseC_-Telco-Customer-Churn.csv")

df.columns = df.columns.str.strip()

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

if "TotalCharges" in df.columns:
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

if "MonthlyCharges" in df.columns:
    df["MonthlyCharges"] = pd.to_numeric(
        df["MonthlyCharges"], errors="coerce"
    )

if "tenure" in df.columns:
    df["tenure"] = pd.to_numeric(
        df["tenure"], errors="coerce"
    )

duplicate_count = df.duplicated().sum()
df = df.drop_duplicates().copy()

for col in df.select_dtypes(include=np.number).columns:
    df[col] = df[col].fillna(df[col].median())

df = df.dropna(subset=["Churn"]).copy()

# 2. DATASET OVERVIEW

print("\n1. DATASET OVERVIEW")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Duplicate Records Removed:", duplicate_count)

print("\nDataset Information:")
df.info()

print("\nFirst 5 Records:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe(include="all").T)

# 3. KPI CALCULATIONS

total_customers = len(df)

churned_customers = (
    df["Churn"].astype(str).str.lower() == "yes"
).sum()

retained_customers = (
    df["Churn"].astype(str).str.lower() == "no"
).sum()

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers else 0
)

retention_rate = (
    retained_customers / total_customers * 100
    if total_customers else 0
)

avg_monthly_charges = (
    df["MonthlyCharges"].mean()
    if "MonthlyCharges" in df.columns else 0
)

avg_tenure = (
    df["tenure"].mean()
    if "tenure" in df.columns else 0
)

total_revenue = (
    df["TotalCharges"].sum()
    if "TotalCharges" in df.columns else 0
)

print("\n2. KEY PERFORMANCE INDICATORS")
print(f"Total Customers: {total_customers:,}")
print(f"Churned Customers: {churned_customers:,}")
print(f"Retained Customers: {retained_customers:,}")
print(f"Churn Rate: {churn_rate:.2f}%")
print(f"Retention Rate: {retention_rate:.2f}%")
print(f"Average Monthly Charges: {avg_monthly_charges:,.2f}")
print(f"Average Tenure: {avg_tenure:.2f} Months")
print(f"Total Revenue: {total_revenue:,.2f}")

# 4. CHURN ANALYSIS

print("\n3. CHURN ANALYSIS")

print("\nChurn Distribution:")
print(df["Churn"].value_counts())

if "Contract" in df.columns:
    print("\nChurn by Contract:")
    print(pd.crosstab(df["Contract"], df["Churn"]))

if "InternetService" in df.columns:
    print("\nChurn by Internet Service:")
    print(pd.crosstab(df["InternetService"], df["Churn"]))

if "PaymentMethod" in df.columns:
    print("\nChurn by Payment Method:")
    print(pd.crosstab(df["PaymentMethod"], df["Churn"]))

# 5. CUSTOMER SEGMENT ANALYSIS

print("\n4. CUSTOMER SEGMENT ANALYSIS")

if "gender" in df.columns:
    print("\nGender Distribution:")
    print(df["gender"].value_counts())

if "SeniorCitizen" in df.columns:
    print("\nSenior Citizen Distribution:")
    print(df["SeniorCitizen"].value_counts())

if "Partner" in df.columns:
    print("\nPartner Distribution:")
    print(df["Partner"].value_counts())

if "Dependents" in df.columns:
    print("\nDependents Distribution:")
    print(df["Dependents"].value_counts())

# 6. REVENUE ANALYSIS

print("\n5. REVENUE ANALYSIS")

if "MonthlyCharges" in df.columns:
    print("\nMonthly Charges Summary:")
    print(df["MonthlyCharges"].describe())

if "TotalCharges" in df.columns:
    print("\nTotal Charges Summary:")
    print(df["TotalCharges"].describe())

if "Churn" in df.columns and "MonthlyCharges" in df.columns:
    print("\nAverage Monthly Charges by Churn:")
    print(df.groupby("Churn")["MonthlyCharges"].mean())

# 7. TENURE ANALYSIS

print("\n6. TENURE ANALYSIS")

if "tenure" in df.columns:
    print("\nTenure Statistics:")
    print(df["tenure"].describe())

    print("\nAverage Tenure by Churn:")
    print(df.groupby("Churn")["tenure"].mean())

# 8. ADDITIONAL BUSINESS INSIGHTS

print("\n7. ADDITIONAL BUSINESS INSIGHTS")

if "Contract" in df.columns:
    contract_churn = pd.crosstab(
        df["Contract"], df["Churn"], normalize="index"
    ) * 100

    print("\nContract-wise Churn Percentage:")
    print(contract_churn.round(2))

if "PaymentMethod" in df.columns:
    payment_churn = pd.crosstab(
        df["PaymentMethod"], df["Churn"], normalize="index"
    ) * 100

    print("\nPayment Method-wise Churn Percentage:")
    print(payment_churn.round(2))

# 9. DASHBOARD PREPARATION

print("\nGENERATING DASHBOARD...")

background_color = "#101827"
card_color = "#1D293B"

fig = plt.figure(figsize=(22, 19), facecolor=background_color)

fig.suptitle(
    "AIRTEL-INSPIRED CUSTOMER CHURN ANALYSIS",
    fontsize=23,
    fontweight="bold",
    color="white",
    y=0.985
)

fig.text(
    0.5, 0.930,
    "Customer Overview | Churn | Revenue | Retention",
    ha="center",
    fontsize=12,
    color="#B8C7DA"
)

gs = fig.add_gridspec(
    4, 4,
    left=0.055,
    right=0.97,
    top=0.90,
    bottom=0.09,
    hspace=1.00,
    wspace=0.35
)

# 10. KPI CARDS

kpis = [
    ("TOTAL CUSTOMERS", f"{total_customers:,}", "#2563EB"),
    ("CHURNED CUSTOMERS", f"{churned_customers:,}", "#DC3545"),
    ("CHURN RATE", f"{churn_rate:.2f}%", "#F59E0B"),
    ("AVG MONTHLY CHARGES", f"{avg_monthly_charges:,.2f}", "#16A085")
]

for i, (label, value, color) in enumerate(kpis):

    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor(card_color)
    ax.set_xticks([])
    ax.set_yticks([])

    for spine in ax.spines.values():
        spine.set_visible(False)

    ax.text(
        0.5, 0.68, label,
        ha="center",
        va="center",
        fontsize=11,
        color="#D1D5DB",
        fontweight="bold",
        transform=ax.transAxes
    )

    ax.text(
        0.5, 0.34, value,
        ha="center",
        va="center",
        fontsize=21,
        color=color,
        fontweight="bold",
        transform=ax.transAxes
    )

# 11. CHART 1 - CHURN DISTRIBUTION

ax1 = fig.add_subplot(gs[1, 0:2])
ax1.set_facecolor(card_color)

churn_counts = df["Churn"].value_counts()

ax1.pie(
    churn_counts.values,
    labels=churn_counts.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#16A085", "#E74C3C"],
    textprops={"color": "white", "fontsize": 11},
    wedgeprops={"width": 0.45, "edgecolor": card_color}
)

ax1.set_title(
    "Customer Churn Distribution",
    color="white",
    fontsize=14,
    fontweight="bold",
    pad=15
)

# 12. CHART 2 - CHURN RATE BY PAYMENT METHOD

ax2 = fig.add_subplot(gs[1, 2:4])
ax2.set_facecolor(card_color)

if "PaymentMethod" in df.columns:

    payment_rate = pd.crosstab(
        df["PaymentMethod"],
        df["Churn"],
        normalize="index"
    ) * 100

    if "Yes" in payment_rate.columns:

        payment_rate["Yes"].sort_values().plot(
            kind="barh",
            ax=ax2,
            color="#F39C12",
            width=0.65
        )

        ax2.set_xlabel("Churn Rate (%)", color="white", labelpad=10)
        ax2.set_ylabel("")
        ax2.tick_params(axis="y", labelsize=9, colors="white")
        ax2.tick_params(axis="x", colors="white")
        ax2.grid(axis="x", alpha=0.2)

ax2.set_title(
    "Churn Rate by Payment Method",
    color="white",
    fontsize=14,
    fontweight="bold",
    pad=12
)

# 13. CHART 3 - TENURE DISTRIBUTION

ax3 = fig.add_subplot(gs[2, 0:2])
ax3.set_facecolor(card_color)

if "tenure" in df.columns:

    ax3.hist(
        df["tenure"].dropna(),
        bins=20,
        color="#3498DB",
        edgecolor="white",
        alpha=0.9
    )

    ax3.set_xlabel("Tenure (Months)", color="white", labelpad=10)
    ax3.set_ylabel("Number of Customers", color="white")
    ax3.tick_params(colors="white")
    ax3.grid(axis="y", alpha=0.2)

ax3.set_title(
    "Customer Tenure Distribution",
    color="white",
    fontsize=14,
    fontweight="bold",
    pad=12
)

# 14. CHART 4 - CHURN BY INTERNET SERVICE

ax4 = fig.add_subplot(gs[2, 2:4])
ax4.set_facecolor(card_color)

if "InternetService" in df.columns:

    internet_data = pd.crosstab(
        df["InternetService"], df["Churn"]
    )

    internet_data.plot(
        kind="bar",
        ax=ax4,
        color=["#16A085", "#E74C3C"],
        width=0.7
    )

    ax4.set_xlabel("Internet Service", color="white", labelpad=10)
    ax4.set_ylabel("Customers", color="white")
    ax4.tick_params(axis="x", colors="white", rotation=0)
    ax4.tick_params(axis="y", colors="white")

    ax4.legend(
        facecolor=card_color,
        labelcolor="white",
        title="Churn"
    )

ax4.set_title(
    "Churn by Internet Service",
    color="white",
    fontsize=14,
    fontweight="bold",
    pad=12
)

ax4.grid(axis="y", alpha=0.2)

# 15. CHART 5 - MONTHLY CHARGES BY CHURN

ax5 = fig.add_subplot(gs[3, 0:2])
ax5.set_facecolor(card_color)

if "MonthlyCharges" in df.columns:

    churn_groups = []
    churn_labels = []

    for category in df["Churn"].dropna().unique():

        values = df.loc[
            df["Churn"] == category,
            "MonthlyCharges"
        ].dropna()

        if len(values) > 0:
            churn_groups.append(values)
            churn_labels.append(category)

    if churn_groups:

        ax5.boxplot(
            churn_groups,
            tick_labels=churn_labels,
            patch_artist=True,
            boxprops={"facecolor": "#3498DB"},
            medianprops={"color": "#F1C40F", "linewidth": 2},
            whiskerprops={"color": "white"},
            capprops={"color": "white"},
            flierprops={
                "marker": "o",
                "markerfacecolor": "#E74C3C",
                "markersize": 3
            }
        )

    ax5.set_xlabel("Churn Status", color="white", labelpad=10)
    ax5.set_ylabel("Monthly Charges", color="white")
    ax5.tick_params(colors="white")
    ax5.grid(axis="y", alpha=0.2)

ax5.set_title(
    "Monthly Charges by Churn Status",
    color="white",
    fontsize=14,
    fontweight="bold",
    pad=12
)

# 16. CHART 6 - CHURN BY CONTRACT TYPE

ax6 = fig.add_subplot(gs[3, 2:4])
ax6.set_facecolor(card_color)

if "Contract" in df.columns:

    contract_data = pd.crosstab(
        df["Contract"], df["Churn"]
    )

    contract_data.plot(
        kind="bar",
        stacked=True,
        ax=ax6,
        color=["#16A085", "#E74C3C"],
        width=0.65
    )

    ax6.set_xlabel("Contract Type", color="white", labelpad=10)
    ax6.set_ylabel("Customers", color="white")
    ax6.tick_params(axis="x", colors="white", rotation=0)
    ax6.tick_params(axis="y", colors="white")

    ax6.legend(
        facecolor=card_color,
        labelcolor="white",
        title="Churn",
        title_fontsize=9
    )

ax6.set_title(
    "Churn by Contract Type",
    color="white",
    fontsize=14,
    fontweight="bold",
    pad=12
)

ax6.grid(axis="y", alpha=0.2)

# 17. FINAL DASHBOARD FORMATTING

for ax in [ax1, ax2, ax3, ax4, ax5, ax6]:

    ax.title.set_color("white")

    for spine in ax.spines.values():
        spine.set_color("#475569")

    ax.xaxis.label.set_color("white")
    ax.yaxis.label.set_color("white")

plt.savefig(
    "Airtel_Churn_Dashboard.png",
    dpi=300,
    facecolor=background_color,
    bbox_inches="tight"
)

print("\nDASHBOARD GENERATED SUCCESSFULLY!")
print("Saved File: Airtel_Churn_Dashboard.png")

print("\nPROJECT ANALYSIS COMPLETED")
print("1. Dataset Overview")
print("2. KPI Calculations")
print("3. Customer Churn Analysis")
print("4. Customer Segment Analysis")
print("5. Revenue Analysis")
print("6. Tenure Analysis")
print("7. Business Insights")
print("8. Dashboard Generation")

plt.show()
