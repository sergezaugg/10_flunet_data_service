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

from flunet_preproc import download_flunet_data, prepare_flunet_data

# Configuration
DATA_DIR = Path("/data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

INTERVAL = int(os.getenv("INTERVAL", 12 * 60 * 60))
INTERVAL = max(INTERVAL, 60*30) # safeguard

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s",)
logger = logging.getLogger(__name__)

param_li = {
    # (1) advanced pre-processing (slope / percent change)
    "time_range_trace_ma": 20,  # 15
    "time_range_stats_ma": 6,
    "ma_n_min": 3,  # 3, # min n to compute slope
    "ma_bin_size": 3,  # 4
    "ma_degree": 1,
    # (2) advanced pre-processing (burden / above Baseline)
    "time_range_basli_bl": 52 * 4,
    "time_range_trace_bl": 20,
    "time_range_stats_bl": 6,
    "bl_n_min": 3,  # min n to compute burden
    "quantile_val": 0.50,  # 0.65 # originally 0.65
    "mad_factor": 0.5,
    "tol_thld": 10,  # 10
    "na_thld": 0.40,  # tolerance for prop NAs
}

FLUNET_DATA_URL = "https://xmart-api-public.who.int/FLUMART/VIW_FNT?$format=csv"

def run_job():
    logger.info("Starting FluNet preprocessing")
    # download and pre-process (do once)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    DATA_PATH = Path(DATA_DIR, "flunet_data" + timestamp + ".pkl")
    df_dat, ts_download, sha256_download, dl_status = download_flunet_data(FLUNET_DATA_URL=FLUNET_DATA_URL)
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
        time.sleep(INTERVAL)



