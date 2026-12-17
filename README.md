Eswatini Socioeconomic Data Analysis (2000–2024)

A Python data science project analysing Eswatini's socioeconomic trends using historical data from the World Bank.

1. Project Overview

This project explores changes in selected socioeconomic indicators in Eswatini between 2000 and 2024.

Using Python, I collected, cleaned, analysed and visualised data covering population, GDP growth, unemployment, inflation, electricity access and internet usage.

The project aims to identify historical patterns and explore relationships between selected indicators through statistical analysis and data visualisation.

2. Project Objectives

- Analyse population trends in Eswatini.
- Examine annual GDP growth.
- Investigate unemployment trends.
- Explore inflation patterns.
- Track electricity access and internet usage.
- Examine relationships between socioeconomic indicators.
- Present findings through clear data visualisations.

3. Technologies and Tools

Technology| Purpose
Python| Data analysis and processing
Pandas| Data manipulation
NumPy| Numerical operations
Matplotlib| Data visualisation
Seaborn| Statistical visualisation
World Bank API| Data collection
PyCharm| Development environment
GitHub| Version control and project hosting

4. Dataset

The project uses six indicators obtained from the World Bank.

Indicator| World Bank Code
Total population| "SP.POP.TOTL"
GDP growth| "NY.GDP.MKTP.KD.ZG"
Unemployment| "SL.UEM.TOTL.ZS"
Inflation| "FP.CPI.TOTL.ZG"
Electricity access| "EG.ELC.ACCS.ZS"
Internet usage| "IT.NET.USER.ZS"

Dataset information

- Country: Eswatini
- Country code: SWZ
- Period: 2000–2024
- Observations: 25 annual records
- Indicators: 6

Data sources:

- "World Bank – Eswatini" (https://data.worldbank.org/country/eswatini)
- "World Bank API" (https://api.worldbank.org/)

5. Project Structure

Eswatini-Data-Analysis/
│
├── data/
│   ├── socioeconomic_data.csv
│   └── cleaned_socioeconomic_data.csv
│
├── notebooks/
│   └── analysis.py
│
├── visualizations/
│   ├── population_trend.png
│   ├── gdp_growth.png
│   ├── unemployment_trend.png
│   ├── access_trends.png
│   ├── correlation_heatmap.png
│   └── gdp_unemployment_relationship.png
│
├── download_data.py
├── requirements.txt
├── findings.md
├── .gitignore
└── README.md

6. Methodology

The analysis followed these stages:

1. Data collection: Retrieved historical indicators using the World Bank API.
2. Data inspection: Examined data types, missing values, duplicate records and descriptive statistics.
3. Data cleaning: Converted columns to numeric formats, organised observations by year and handled missing values.
4. Exploratory data analysis: Examined trends and relationships between indicators.
5. Visualisation: Created graphs to communicate the results.
6. Interpretation: Summarised findings and identified limitations.

7. Data Visualisations

The following graphs were generated using Matplotlib and Seaborn.

7.1 Population Trend

Shows changes in Eswatini's total population between 2000 and 2024.

"Population Trend" (visualizations/population_trend.png)

7.2 GDP Growth

Illustrates annual GDP growth over the study period.

"GDP Growth" (visualizations/gdp_growth.png)

7.3 Unemployment Trend

Shows changes in the estimated unemployment rate.

"Unemployment Trend" (visualizations/unemployment_trend.png)

7.4 Electricity Access and Internet Usage

Compares improvements in access to electricity and internet usage.

"Access Trends" (visualizations/access_trends.png)

7.5 Correlation Heatmap

Displays correlations between the selected socioeconomic indicators.

"Correlation Heatmap" (visualizations/correlation_heatmap.png)

7.6 GDP Growth and Unemployment Relationship

Explores the relationship between annual GDP growth and unemployment.

"GDP and Unemployment Relationship" (visualizations/gdp_unemployment_relationship.png)

8. Key Findings

The analysis identified several observations:

- Population increased from approximately 1.04 million in 2000 to 1.24 million in 2024.
- Average annual GDP growth was approximately 2.96%.
- Unemployment increased from approximately 24.55% in 2000 to 34.64% in 2024.
- Electricity access reached approximately 89.3% in 2024.
- Internet usage reached approximately 63.4% in 2024.
- GDP growth and unemployment had a weak negative correlation of approximately -0.165.

These findings describe patterns in the available data. They do not establish causal relationships.

For more detailed observations, see "findings.md" (findings.md).

9. Limitations

- Five inflation observations covering 2020–2024 were unavailable.
- Some indicators are based on estimates that may be revised.
- The unemployment indicator is a modelled estimate rather than a direct count of unemployed individuals.
- Correlation does not establish causation.
- Some statistical calculations use fewer than 25 observations because of missing values.

Missing inflation values were retained as missing rather than replaced with unsupported estimates.

10. Running the Project

Requirements

- Python 3
- Internet connection for downloading World Bank data

Step 1: Clone the repository

git clone https://github.com/patric-man79/Eswatini-Data-Analysis.git

Step 2: Open the project

Open the downloaded folder in PyCharm or another Python IDE.

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Download the dataset

python download_data.py

Step 5: Run the analysis

python notebooks/analysis.py

The analysis generates statistical summaries and saves the visualisations in the "visualizations" directory.

11. Author

Computer Science Student

Eswatini Medical Christian University (EMCU)

12. Project Status

The initial data collection, cleaning, exploratory analysis and visualisation stages have been completed.

This project was developed as part of my learning and practical experience in Python programming and data analysis.

13. Disclaimer

This project is intended for educational and portfolio purposes. The findings are based on historical World Bank data and should not be treated as professional economic forecasts or policy conclusions.
