import requests
import os
import zipfile

download_uris = [
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2018_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q2.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q3.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2019_Q4.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2020_Q1.zip",
    "https://divvy-tripdata.s3.amazonaws.com/Divvy_Trips_2220_Q1.zip",
]


def main():
    # your code here
    print('Start Exercise 1')

    # Create 'downloads' folder if it doesn't exist
    directory_name = 'downloads'
    os.makedirs(directory_name, exist_ok=True)

    # Download each file from URIs
    # TODO - handle cases that may not work for download or unzipping
    for name in download_uris:
        response = requests.get(name, stream=True)
        if response.status_code != 200:
            print(f"Failed to download {name} (status code: {response.status_code})")
            continue

        local_zip_filename = os.path.join(directory_name, os.path.basename(name))
        print(local_zip_filename)
        try:
            with open(local_zip_filename, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
            print(f"Successfully downloaded {name}")
        except Exception as e:
            print(f"An unexpected error occurred while downloading: {e}")
            continue
        
        # Extract each file
        try:
            with zipfile.ZipFile(local_zip_filename, "r") as zip_ref:
                zip_ref.extractall(directory_name)
                print(f"Extracted {local_zip_filename} to {directory_name}")
        except zipfile.BadZipFile: 
            print(f"Error: '{local_zip_filename}' is not a valid zip file.")
        except FileNotFoundError:
            print(f"Error: Zip file '{local_zip_filename}' not found.")
        except Exception as e:
            print(f"An unexpected error occurred while extracting: {e}")

        try:
            os.remove(local_zip_filename)
            print(f"File '{local_zip_filename}' deleted successfully.")
        except FileNotFoundError:
            print(f"Error: File '{local_zip_filename}' not found.")
        except Exception as e:
            print(f"An error occurred: {e}")
                

    print('End Exercise 1')


if __name__ == "__main__":
    main()
