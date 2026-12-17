import pandas as pd
from pathlib import Path

# Locate the dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "socioeconomic_data.csv"

# Load the dataset
df = pd.read_csv(file_path, index_col="year")

# 1. Display the first five records
print("FIRST FIVE RECORDS")
print(df.head())

# 2. Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

# 3. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 4. Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 5. Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# 6. Display available years
print("\nYEAR RANGE")
print("First year:", df.index.min())
print("Last year:", df.index.max())

# 7. Display column names
print("\nINDICATORS")
print(df.columns.tolist())

# Investigate missing inflation values

print("\nMISSING INFLATION YEARS")

missing_years = df[df["inflation"].isnull()]

print(missing_years[["inflation"]])

# Display all available inflation values
print("\nAVAILABLE INFLATION DATA")

print(df["inflation"].dropna())

# Check the percentage of missing data
missing_percentage = (
    df["inflation"].isnull().sum() / len(df)
) * 100

print("\nMissing inflation percentage:")
print(round(missing_percentage, 2), "%")

# DATA CLEANING

print("\nSTARTING DATA CLEANING")

# Create a copy of the original dataset
cleaned_df = df.copy()

# Ensure all indicator columns are numeric
for column in cleaned_df.columns:
    cleaned_df[column] = pd.to_numeric(
        cleaned_df[column], errors="coerce"
    )

# Sort observations by year
cleaned_df = cleaned_df.sort_index()

# Check and remove duplicate years, if any
cleaned_df = cleaned_df[
    ~cleaned_df.index.duplicated(keep="first")
]

# Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING")
print(cleaned_df.isnull().sum())

# Save the cleaned dataset
cleaned_df.to_csv(
    project_folder / "data" / "cleaned_socioeconomic_data.csv"
)

print("\nCLEANING COMPLETED")
print("Dataset shape:", cleaned_df.shape)
print("Cleaned dataset saved successfully!")

# ==========================================
# EXPLORATORY DATA ANALYSIS AND VISUALISATION
# ==========================================

import matplotlib.pyplot as plt
import seaborn as sns

# Create the visualization folder if necessary
visual_folder = project_folder / "visualizations"
visual_folder.mkdir(exist_ok=True)

# Set a consistent visual style
sns.set_theme(style="whitegrid")

print("\nCREATING DATA VISUALIZATIONS...")


# 1. POPULATION TREND
plt.figure(figsize=(10, 5))

plt.plot(
    cleaned_df.index,
    cleaned_df["population"] / 1_000_000,
    marker="o"
)

plt.title("Population of Eswatini (2000–2024)")
plt.xlabel("Year")
plt.ylabel("Population (Millions)")
plt.tight_layout()

plt.savefig(visual_folder / "population_trend.png")
plt.show()


# 2. GDP GROWTH
plt.figure(figsize=(10, 5))

plt.plot(
    cleaned_df.index,
    cleaned_df["gdp_growth"],
    marker="o"
)

plt.axhline(y=0, linestyle="--", color="red")

plt.title("GDP Growth in Eswatini (2000–2024)")
plt.xlabel("Year")
plt.ylabel("GDP Growth (%)")
plt.tight_layout()

plt.savefig(visual_folder / "gdp_growth.png")
plt.show()


# 3. UNEMPLOYMENT TREND
plt.figure(figsize=(10, 5))

plt.plot(
    cleaned_df.index,
    cleaned_df["unemployment"],
    marker="o"
)

plt.title("Unemployment Trend in Eswatini (2000–2024)")
plt.xlabel("Year")
plt.ylabel("Unemployment (%)")
plt.tight_layout()

plt.savefig(visual_folder / "unemployment_trend.png")
plt.show()


# 4. ELECTRICITY AND INTERNET ACCESS
plt.figure(figsize=(10, 5))

plt.plot(
    cleaned_df.index,
    cleaned_df["electricity_access"],
    marker="o",
    label="Electricity Access"
)

plt.plot(
    cleaned_df.index,
    cleaned_df["internet_users"],
    marker="o",
    label="Internet Users"
)

plt.title("Electricity Access and Internet Usage")
plt.xlabel("Year")
plt.ylabel("Percentage (%)")
plt.legend()
plt.tight_layout()

plt.savefig(visual_folder / "access_trends.png")
plt.show()


# 5. CORRELATION HEATMAP
plt.figure(figsize=(10, 7))

correlation = cleaned_df.corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Between Socioeconomic Indicators")
plt.tight_layout()

plt.savefig(visual_folder / "correlation_heatmap.png")
plt.show()


print("\nALL VISUALIZATIONS CREATED SUCCESSFULLY!")

# ==========================================
# STATISTICAL INVESTIGATION
# ==========================================

print("\nSTATISTICAL INVESTIGATION")

# Compare unemployment at selected years
selected_years = [2000, 2007, 2016, 2019, 2020, 2022, 2024]

print("\nUNEMPLOYMENT AT SELECTED YEARS")

print(
    cleaned_df.loc[
        selected_years, ["unemployment"]
    ]
)

# Calculate percentage-point change
unemployment_change = (
    cleaned_df.loc[2024, "unemployment"]
    - cleaned_df.loc[2000, "unemployment"]
)

print("\nUNEMPLOYMENT CHANGE (2000-2024)")
print(round(unemployment_change, 2), "percentage points")

# Calculate average GDP growth
average_gdp = cleaned_df["gdp_growth"].mean()

print("\nAVERAGE GDP GROWTH")
print(round(average_gdp, 2), "%")

# Calculate average electricity access
average_electricity = (
    cleaned_df["electricity_access"].mean()
)

print("\nAVERAGE ELECTRICITY ACCESS")
print(round(average_electricity, 2), "%")

# Compare GDP growth and unemployment

comparison = cleaned_df[
    ["gdp_growth", "unemployment"]
].dropna()

print("\nGDP AND UNEMPLOYMENT CORRELATION")

print(
    comparison["gdp_growth"].corr(
        comparison["unemployment"]
    )
)

# Calculate year-to-year unemployment changes

print("\nYEARLY UNEMPLOYMENT CHANGES")

print(
    cleaned_df["unemployment"].diff().round(2)
)

# Identify the highest and lowest unemployment years

print("\nHIGHEST UNEMPLOYMENT")

print(cleaned_df["unemployment"].idxmax())
print(cleaned_df["unemployment"].max())

print("\nLOWEST UNEMPLOYMENT")

print(cleaned_df["unemployment"].idxmin())
print(cleaned_df["unemployment"].min())

# GDP GROWTH AND UNEMPLOYMENT RELATIONSHIP

plt.figure(figsize=(9, 6))

sns.regplot(
    data=comparison,
    x="gdp_growth",
    y="unemployment",
    scatter_kws={"alpha": 0.7},
    line_kws={"color": "red"}
)

plt.title("GDP Growth vs Unemployment in Eswatini")
plt.xlabel("GDP Growth (%)")
plt.ylabel("Unemployment (%)")

plt.tight_layout()

plt.savefig(
    visual_folder / "gdp_unemployment_relationship.png"
)

plt.show()

