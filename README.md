Eswatini Socioeconomic Data Analysis (2000–2024)

A Python data analysis project exploring socioeconomic trends in Eswatini using historical data from the World Bank.

Project Overview

This project examines how selected socioeconomic indicators in Eswatini have changed between 2000 and 2024.

It uses Python to collect, clean, analyse and visualise data. The aim is to identify historical trends and explore relationships between economic and social indicators.

Objectives

- Examine population changes in Eswatini.
- Analyse annual GDP growth.
- Investigate unemployment trends.
- Examine electricity access and internet usage.
- Explore relationships between socioeconomic indicators.
- Present findings through statistical analysis and visualisations.

Technologies Used

- Python 3
- Pandas
- Matplotlib
- Seaborn
- World Bank Open Data API
- PyCharm

Dataset

The project uses six indicators from the World Bank:

Indicator| World Bank Code
Total population| SP.POP.TOTL
GDP growth (annual %)| NY.GDP.MKTP.KD.ZG
Unemployment (% of labour force)| SL.UEM.TOTL.ZS
Inflation, consumer prices (annual %)| FP.CPI.TOTL.ZG
Access to electricity (%)| EG.ELC.ACCS.ZS
Individuals using the internet (%)| IT.NET.USER.ZS

- Country: Eswatini
- Country code: SWZ
- Period: 2000–2024
- Observations: 25 annual records

Data source: "World Bank Open Data" (https://data.worldbank.org/country/eswatini)

The data is retrieved through the "World Bank API" (https://api.worldbank.org/).

Project Structure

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

Analysis Process

The project follows these main stages:

1. Data collection: Retrieved historical socioeconomic indicators from the World Bank API.
2. Data inspection: Examined data types, missing values, duplicate records and descriptive statistics.
3. Data cleaning: Prepared the dataset and retained missing values rather than replacing them with unsupported figures.
4. Exploratory data analysis: Examined historical trends and relationships between indicators.
5. Visualisation: Created line graphs, a correlation heatmap and a GDP–unemployment scatter plot.
6. Interpretation: Summarised the findings and identified limitations.

Key Findings

Some of the main observations from the analysis include:

- Population increased from approximately 1.04 million in 2000 to 1.24 million in 2024.
- Average annual GDP growth was approximately 2.96%.
- Unemployment increased from approximately 24.55% in 2000 to 34.64% in 2024.
- Electricity access reached approximately 89.3% in 2024.
- Internet usage reached approximately 63.4% in 2024.
- The correlation between GDP growth and unemployment was approximately -0.165, indicating a weak negative relationship.

These findings describe the downloaded dataset and should not be interpreted as proof of cause and effect.

Missing Data and Limitations

Five inflation observations, covering 2020–2024, were unavailable in the downloaded dataset.

These values were retained as missing rather than replaced with zeros or estimated values.

Other limitations include the use of only six indicators, reliance on historical data and the fact that correlation does not establish causation.

Some World Bank indicators are modelled estimates and may be revised.

How to Run the Project

1. Clone the repository

git clone https://github.com/patric-man79/Eswatini-Data-Analysis.git

2. Open the project

Open the downloaded folder in PyCharm or another Python IDE.

3. Install dependencies

pip install -r requirements.txt

4. Download the data

Run:

python download_data.py

Make sure the "data" folder exists before running the downloader.

An internet connection is required to retrieve data from the World Bank API.

5. Run the analysis

Run:

python notebooks/analysis.py

The analysis produces statistical summaries and saves visualisations in the "visualizations" folder.

Author

Computer Science Student

Eswatini Medical Christian University (EMCU)

Project Status

Completed initial data collection, cleaning, exploratory analysis and visualisation. Further analysis and improvements may be added.

Disclaimer

This project is intended for educational and portfolio purposes. The findings are based on historical World Bank data and should not be treated as professional economic forecasts or policy conclusions.