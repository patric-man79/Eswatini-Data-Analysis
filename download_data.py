
import pandas as pd
import json
import time
from urllib.request import urlopen
from urllib.parse import urlencode

indicators = {
    "population": "SP.POP.TOTL",
    "gdp_growth": "NY.GDP.MKTP.KD.ZG",
    "unemployment": "SL.UEM.TOTL.ZS",
    "inflation": "FP.CPI.TOTL.ZG",
    "electricity_access": "EG.ELC.ACCS.ZS",
    "internet_users": "IT.NET.USER.ZS"
}

data = {}

print("Downloading Eswatini socioeconomic data...\n")

for name, code in indicators.items():

    url = (
        f"https://api.worldbank.org/v2/country/SWZ/"
        f"indicator/{code}?"
        + urlencode({
            "format": "json",
            "date": "2000:2024",
            "per_page": 100
        })
    )

    for attempt in range(1, 4):

        try:
            print(f"Downloading {name} (attempt {attempt}/3)...")

            with urlopen(url, timeout=120) as response:
                result = json.loads(
                    response.read().decode("utf-8")
                )

            records = result[1] if len(result) > 1 else []

            for record in records:

                year = int(record["date"])
                value = record["value"]

                if year not in data:
                    data[year] = {}

                data[year][name] = value

            print(f"{name} downloaded successfully.\n")
            break

        except Exception as error:

            print(f"Attempt {attempt} failed: {error}")

            if attempt < 3:
                print("Retrying in 5 seconds...\n")
                time.sleep(5)
            else:
                print(f"Could not download {name}.\n")

    time.sleep(3)

if data:

    df = pd.DataFrame.from_dict(data, orient="index")

    df.index.name = "year"
    df = df.sort_index()

    df.to_csv("data/socioeconomic_data.csv")

    print("\nData collection completed!")
    print("\n", df.head())
    print("\nDataset shape:", df.shape)

else:
    print("\nNo data was downloaded.")
