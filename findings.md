Eswatini Socioeconomic Data Analysis (2000–2024)

1. Introduction

This project examines socioeconomic trends in Eswatini between 2000 and 2024. It uses Python and data from the World Bank to investigate population, GDP growth, unemployment, inflation, electricity access and internet usage.

The main purpose is to identify changes over time, explore relationships between indicators and present the findings through statistical analysis and data visualisation.

2. Methodology

The dataset was collected from the World Bank API using Python. Pandas was used for data handling and cleaning, while Matplotlib and Seaborn were used to produce visualisations.

The analysis involved:

- Collecting six socioeconomic indicators.
- Inspecting the dataset for missing values and duplicate records.
- Cleaning and preparing the data.
- Calculating descriptive statistics.
- Examining correlations between indicators.
- Creating graphs to identify historical trends.

The dataset contains 25 annual observations covering 2000 to 2024.

3. Key Findings

3.1 Population

Eswatini's population increased from approximately 1.04 million in 2000 to 1.24 million in 2024. This indicates steady population growth over the period.

3.2 Economic Growth

Average annual GDP growth was approximately 2.96%. However, the figures varied across the period, indicating that economic growth was not consistent every year.

3.3 Unemployment

Unemployment increased from approximately 24.55% in 2000 to 34.64% in 2024, representing an increase of 10.10 percentage points.

The lowest recorded value in the dataset was approximately 22.72% in 2016, while the highest was approximately 36.47% in 2022.

The largest annual increase occurred in 2020, when unemployment rose by approximately 4.76 percentage points compared with the previous year.

3.4 Electricity Access

Average electricity access was approximately 54.81% across the study period. The indicator increased considerably, reaching approximately 89.3% by 2024.

3.5 Internet Usage

Internet usage also increased substantially. The dataset records approximately 0.93% in 2000 and 63.4% in 2024.

This suggests significant growth in internet adoption over the period.

3.6 Relationship Between GDP Growth and Unemployment

The Pearson correlation coefficient between GDP growth and unemployment was approximately -0.165.

This indicates a weak negative relationship. In this dataset, higher GDP growth tended to be associated with slightly lower unemployment, but the relationship was not strong.

Correlation does not establish causation, and other economic and social factors may influence unemployment.

4. Limitations

The analysis has several limitations:

1. Five inflation observations, covering 2020–2024, were missing from the downloaded dataset.
2. The analysis covers only six indicators and therefore does not represent every aspect of Eswatini's economy.
3. The study uses historical data and does not predict future economic conditions.
4. Correlations between indicators do not prove that one variable causes changes in another.
5. Some World Bank indicators are estimates and may be revised over time.

Missing inflation values were retained rather than replaced with invented or assumed figures.

5. Recommendations

Based on the observed trends, the following areas deserve further investigation:

- Employment creation: Investigate factors contributing to the high unemployment levels and identify sectors with potential for job creation.
- Skills development: Examine whether education and technical training align with labour-market needs.
- Digital development: Explore how expanding internet access can support education, business and employment opportunities.
- Electricity access: Investigate communities that still lack reliable electricity access.
- Further research: Include additional indicators such as poverty, education, investment and sector-specific employment in future studies.

These recommendations are areas for further research and consideration, not proven solutions established by this analysis.

6. Conclusion

The analysis shows that Eswatini experienced population growth and substantial improvements in electricity access and internet usage between 2000 and 2024.

However, unemployment remained a significant concern, increasing overall during the study period. GDP growth averaged approximately 2.96%, while its relationship with unemployment was weakly negative.

The project demonstrates how Python can be used to collect, clean, analyse and visualise real-world socioeconomic data. It also shows the importance of examining data quality and interpreting statistical results carefully.

7. Tools and Technologies

- Python 3
- Pandas
- Matplotlib
- Seaborn
- World Bank Open Data API
- PyCharm
- Git and GitHub