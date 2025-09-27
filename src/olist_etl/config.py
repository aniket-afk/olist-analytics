from pathlib import Path
import os

DATA_DIR = Path(os.getenv("DATA_DIR", "./data"))
RAW = DATA_DIR / "raw"
INTERIM = DATA_DIR / "interim"
CURATED = DATA_DIR / "curated"
for p in (RAW, INTERIM, CURATED):
    p.mkdir(parents=True, exist_ok=True)
