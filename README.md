Eswatini Socioeconomic Data Analysis (2000–2024)

A Python data analysis project exploring socioeconomic trends in Eswatini using historical data from the World Bank.

1. Project Overview

This project examines changes in selected socioeconomic indicators in Eswatini between 2000 and 2024.

Python was used to collect, clean, analyse and visualise the data. The analysis focuses on population, economic performance, unemployment, inflation, electricity access and internet usage.

The purpose is to identify historical trends and explore relationships between these indicators using data analysis techniques.

2. Project Objectives

- Examine population changes in Eswatini.
- Analyse annual GDP growth.
- Investigate unemployment trends.
- Examine inflation over the study period.
- Track electricity access and internet usage.
- Explore relationships between selected socioeconomic indicators.
- Present the findings through statistical analysis and visualisations.

3. Technologies Used

- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- World Bank Open Data API
- PyCharm

4. Dataset

The project uses six indicators obtained from the World Bank.

Indicator| World Bank Code
Total population| "SP.POP.TOTL"
GDP growth (annual %)| "NY.GDP.MKTP.KD.ZG"
Unemployment (% of labour force)| "SL.UEM.TOTL.ZS"
Inflation, consumer prices (annual %)| "FP.CPI.TOTL.ZG"
Access to electricity (%)| "EG.ELC.ACCS.ZS"
Individuals using the internet (%)| "IT.NET.USER.ZS"

Dataset details

- Country: Eswatini
- Country code: SWZ
- Period: 2000–2024
- Observations: 25 annual records
- Number of indicators: 6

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

6. Analysis Process

The project follows these main stages:

1. Data collection: Retrieved historical socioeconomic indicators using the World Bank API.
2. Data inspection: Examined data types, missing values, duplicate records and descriptive statistics.
3. Data cleaning: Converted values to appropriate numeric formats, organised the records by year and handled missing observations.
4. Exploratory data analysis: Examined trends and relationships between the selected indicators.
5. Visualisation: Created line graphs, a correlation heatmap and a GDP growth versus unemployment scatter plot.
6. Interpretation: Summarised the findings and identified limitations.

7. Key Findings

The analysis produced several observations:

- Population increased from approximately 1.04 million in 2000 to 1.24 million in 2024.
- Average annual GDP growth was approximately 2.96%.
- Unemployment increased from approximately 24.55% in 2000 to 34.64% in 2024.
- Electricity access reached approximately 89.3% in 2024.
- Internet usage reached approximately 63.4% in 2024.
- The correlation between GDP growth and unemployment was approximately -0.165, indicating a weak negative relationship.

These results describe patterns in the available dataset. They do not establish that one indicator caused changes in another.

More detailed observations are available in "findings.md" (findings.md).

8. Visualisations

The project includes six visualisations:

1. Population trend
2. GDP growth
3. Unemployment trend
4. Electricity access and internet usage
5. Correlation heatmap
6. Relationship between GDP growth and unemployment

The generated images are stored in the "visualizations/" directory.

9. Missing Data and Limitations

Five inflation observations covering 2020–2024 were unavailable in the downloaded dataset. These values were retained as missing rather than replaced with zero or unsupported estimates.

Other limitations include:

- The analysis covers only six socioeconomic indicators.
- Some World Bank indicators are modelled estimates and may be revised.
- The unemployment indicator is an estimate rather than a direct count of unemployed individuals.
- Correlation does not establish causation.
- Calculations involving missing values may use fewer than 25 observations.

These limitations should be considered when interpreting the findings.

10. How to Run the Project

Step 1: Clone the repository

git clone https://github.com/patric-man79/Eswatini-Data-Analysis.git

Step 2: Open the project

Open the downloaded project folder in PyCharm or another Python IDE.

Step 3: Install dependencies

pip install -r requirements.txt

Step 4: Download the data

Run:

python download_data.py

An internet connection is required to retrieve the data from the World Bank API. Make sure the "data" directory exists before running the downloader.

Step 5: Run the analysis

Run:

python notebooks/analysis.py

The analysis produces statistical summaries and saves the generated visualisations in the "visualizations" directory.

11. Author

Computer Science Student

Eswatini Medical Christian University (EMCU)

12. Project Status

The initial data collection, cleaning, exploratory analysis and visualisation stages have been completed. Further analysis and improvements may be added.

13. Disclaimer

This project is intended for educational and portfolio purposes. The findings are based on historical World Bank data and should not be treated as professional economic forecasts or policy conclusions.
