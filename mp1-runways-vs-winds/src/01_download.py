"""Download today's OurAirports airports.csv and runways.csv into DATA_DIR/raw.

The files change every night, so each copy gets today's date in its name
(e.g. 2026-12-18_runways.csv). Later scripts read these local copies, so the
results stay reproducible.

Run from the project folder (mp1-runways-vs-winds):
    python src/01_download.py
"""
import os
from datetime import date
from pathlib import Path
from urllib.request import urlretrieve

from dotenv import load_dotenv

BASE_URL = "https://davidmegginson.github.io/ourairports-data/"
FILES = ["airports.csv", "runways.csv"]

load_dotenv()  # copies the variables from the .env file into os.environ

# 1. Where to save: read DATA_DIR from .env (text), stop if it is missing.
data_dir_text = os.getenv("DATA_DIR")  # e.g. "L:/GeoAI_Bootcamp/data/mp1"
if data_dir_text is None:
    raise SystemExit("DATA_DIR is missing in .env")
data_dir = Path(data_dir_text)  # text -> Path, so we can join folders with "/"

# 2. The raw folder inside it; create it if it does not exist yet.
raw_dir = data_dir / "raw"  # L:/GeoAI_Bootcamp/data/mp1/raw
raw_dir.mkdir(parents=True, exist_ok=True)

# 3. Today's date as text, used in the file names.
today = date.today().isoformat()  # "2026-12-18"

for name in FILES:
    # 4. Full path of the copy, e.g. .../raw/2026-12-18_runways.csv
    target = raw_dir / f"{today}_{name}"

    if target.exists():
        print(f"skip  {target.name} (already downloaded today)")
        continue

    urlretrieve(BASE_URL + name, target)  # download the file and save it as target
    print(f"saved {target.name}  {target.stat().st_size / 1e6:.1f} MB")
