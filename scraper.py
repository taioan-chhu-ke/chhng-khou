import os
import requests
import zipfile
from datetime import datetime

# Constants
THBK_START_YEAR = 101
THBK_END_YEAR = datetime.now().year - 1911  # THBK year for current Gregorian year
QUARTERS = ['S1', 'S2', 'S3', 'S4']
BASE_URL = 'https://plvr.land.moi.gov.tw/DownloadSeason?season={season}&type=zip&fileName=lvr_landcsv.zip'

# Generate all $SEASON combinations
seasons = [f"{year}{q}" for year in range(THBK_START_YEAR, THBK_END_YEAR + 1) for q in QUARTERS]

for season in seasons:
    folder = season
    os.makedirs(folder, exist_ok=True)
    out_path = os.path.join(folder, 'lvr_landcsv.zip')
    # Check if zip already exists
    if not os.path.exists(out_path):
        url = BASE_URL.format(season=season)
        print(f"Downloading {url} -> {out_path}")
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            with open(out_path, 'wb') as f:
                f.write(response.content)
        except Exception as e:
            print(f"Failed to download {season}: {e}")
            continue
    else:
        print(f"{out_path} already exists, skipping download.")
    # Unzip the file
    try:
        with zipfile.ZipFile(out_path, 'r') as zip_ref:
            zip_ref.extractall(folder)
        print(f"Unzipped {out_path} to {folder}")
    except Exception as e:
        print(f"Failed to unzip {out_path}: {e}")
