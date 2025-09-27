from kaggle.api.kaggle_api_extended import KaggleApi
from zipfile import ZipFile
from pathlib import Path
import shutil
from .config import RAW
import os

def _extract(zip_path: Path, out_dir: Path):
    with ZipFile(zip_path) as z:
        z.extractall(out_dir)

def fetch():
    api = KaggleApi(); api.authenticate()

    core_zip = RAW/"olist_core.zip"
    mkt_zip  = RAW/"olist_mkt.zip"

    api.dataset_download_files(os.getenv("KAGGLE_DATASET_CORE","olistbr/brazilian-ecommerce"),
                               path=RAW, force=True, quiet=False)
    dl1 = RAW/"brazilian-ecommerce.zip"
    if dl1.exists(): shutil.move(dl1, core_zip)

    api.dataset_download_files(os.getenv("KAGGLE_DATASET_MKT","olistbr/marketing-funnel-olist"),
                               path=RAW, force=True, quiet=False)
    dl2 = RAW/"marketing-funnel-olist.zip"
    if dl2.exists(): shutil.move(dl2, mkt_zip)

    _extract(core_zip, RAW)
    _extract(mkt_zip, RAW)
