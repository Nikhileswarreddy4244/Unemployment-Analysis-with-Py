import os
import urllib.request

def download_file(url, destination):
    print(f"Downloading {url} to {destination}...")
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(destination), exist_ok=True)
        # Download
        urllib.request.urlretrieve(url, destination)
        print("Download successful!")
    except Exception as e:
        print(f"Error downloading {url}: {e}")

if __name__ == "__main__":
    dataset_dir = os.path.join(os.getcwd(), "dataset")
    
    url_1 = "https://raw.githubusercontent.com/ashviniraykar/oibsip_taskno/main/Unemployment%20in%20India.csv"
    dest_1 = os.path.join(dataset_dir, "Unemployment in India.csv")
    
    url_2 = "https://raw.githubusercontent.com/ashviniraykar/oibsip_taskno/main/Unemployment_Rate_upto_11_2020.csv"
    dest_2 = os.path.join(dataset_dir, "Unemployment_Rate_upto_11_2020.csv")
    
    download_file(url_1, dest_1)
    download_file(url_2, dest_2)
