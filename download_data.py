
import pandas as pd
import json
import time
from pathlib import Path
from urllib.request import urlopen
from urllib.parse import urlencode

# Locate the project and data folder
project_folder = Path(__file__).resolve().parent
data_folder = project_folder / "data"

# Create the data folder if it does not exist
data_folder.mkdir(exist_ok=True)

# World Bank indicators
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

# Download each indicator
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

    downloaded = False

    for attempt in range(1, 4):

        try:
            print(f"Downloading {name} (attempt {attempt}/3)...")

            with urlopen(url, timeout=120) as response:
                result = json.loads(
                    response.read().decode("utf-8")
                )

            if not isinstance(result, list) or len(result) < 2:
                raise ValueError("Unexpected API response.")

            records = result[1]

            if records is None:
                raise ValueError("No records returned.")

            for record in records:
                year = int(record["date"])
                value = record["value"]

                if year not in data:
                    data[year] = {}

                data[year][name] = value

            downloaded = True
            print(f"{name} downloaded successfully.\n")
            break

        except Exception as error:
            print(f"Attempt {attempt} failed: {error}")

            if attempt < 3:
                print("Retrying in 5 seconds...\n")
                time.sleep(5)

    if not downloaded:
        raise RuntimeError(
            f"Failed to download {name}. "
            "Please check your internet connection and try again."
        )

    time.sleep(3)

# Save the collected dataset
if data:

    df = pd.DataFrame.from_dict(data, orient="index")

    df.index.name = "year"
    df = df.sort_index()

    output_file = data_folder / "socioeconomic_data.csv"

    df.to_csv(output_file)

    print("\nData collection completed!")
    print(df.head())
    print("\nDataset shape:", df.shape)
    print(f"\nFile saved to: {output_file}")

else:
    print("\nNo data was downloaded.")
