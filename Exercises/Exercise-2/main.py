import requests
import pandas # type: ignore
from bs4 import BeautifulSoup # type: ignore


def main():
    print("Start Exercise 2")
    target_time = '2024-01-19 14:59	'.strip()

    # Scrape site
    url = "https://www.ncei.noaa.gov/data/local-climatological-data/access/2021/"
    resp = requests.get(url)
    resp.raise_for_status()  # make sure request succeeded
    soup = BeautifulSoup(resp.text, "html.parser")
    
    rows = soup.find_all('tr')
    for row in rows:
        cols = row.find_all('td')

        # Ignore rows with no date
        if len(cols) < 2:
            continue

        # Ignore rows with non-matching date
        last_modified = cols[1].text.strip()
        if last_modified != target_time:
            continue

        file_name = cols[0].text.strip()
        file_uri = f"{url}{file_name}"

        break
        
    try:
        response = requests.get(file_uri, stream=True)
        if response.status_code != 200:
            print(f"Failed to download {file_uri} (status code: {response.status_code})")

        with open(file_name, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        print(f"Successfully downloaded {file_uri}")
    except Exception as e:
        print(f"An unexpected error occurred while downloading: {e}")

    # Open with pandas, find highest HourlyDryBulbTemperature
    df = pandas.read_csv(file_name)
    max_value = df["HourlyDryBulbTemperature"].max()
    max_indices = df.index[df["HourlyDryBulbTemperature"] == max_value].tolist()
    print(f"Max value: {max_value} in row(s) {max_indices}")
        

    print("End Exercise 2")


if __name__ == "__main__":
    main()
