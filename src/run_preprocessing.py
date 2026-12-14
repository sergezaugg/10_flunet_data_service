#---------------
# Author: Serge Zaugg
# Descript: Docker wrapper around flunet_preproc
#---------------

import os
import time
import logging
from pathlib import Path
import pickle
from datetime import datetime, timezone
import json

from flunet_preproc import download_flunet_data, prepare_flunet_data

# Configuration
DATA_DIR = Path("/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# env var for re-download intervall
INTERVAL = max(int(os.getenv("INTERVAL", 12 * 60 * 60)), 60*30) # with default and safeguard
# env var to switch json params
PAR = int(os.getenv("PAR", 0))
# env var to pass Flunet Data URL
DURL = os.getenv("DURL", "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv")

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s",)
logger = logging.getLogger(__name__)

# with open(f"config/params_{PAR}.json", encoding="utf-8") as f:
#     param_li = json.load(f)
with open(f"/app/config/params_{PAR}.json", encoding="utf-8") as f:
    param_li = json.load(f)

def run_job():
    logger.info("Starting FluNet preprocessing")
    # download and pre-process (do once)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    DATA_PATH = Path(DATA_DIR, "flunet_data" + timestamp + ".pkl")
    df_dat, ts_download, sha256_download, dl_status = download_flunet_data(FLUNET_DATA_URL=DURL)
    prep_li = prepare_flunet_data(df_dat, param_li, ts_download, sha256_download, dl_status)
    # Export prepared data
    with open(DATA_PATH, "wb") as f:
        pickle.dump(prep_li, f, protocol=pickle.HIGHEST_PROTOCOL)
    logger.info("Preprocessing completed successfully")

if __name__ == "__main__":
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    while True:
        try:
            run_job()
        except Exception:
            logger.exception("Preprocessing failed")
        logger.info(f"Next execution in {INTERVAL} seconds")
        logger.info(f"Using parameter set {PAR}")
        logger.info(f"Data URL: {DURL}")
        time.sleep(INTERVAL)



