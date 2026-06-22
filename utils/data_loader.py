import os
from pathlib import Path
from logger import get_logger
import yfinance as yf
import pandas as pd

# configuring debug (because info and debug logging is not printed by default)
logger = get_logger(__name__)


def transform_dataframe(data: pd.DataFrame, ticker: str) -> pd.DataFrame:
    data.columns = data.columns.droplevel(1)
    data.columns.name = None
    data["Ticker"] = ticker
    return data

    


def get_data_by_ticker(ticker: str, start_date: str, end_date: str) -> pd.DataFrame:
    '''This function first checks if we have the data available in the data folder, if not then 
    it downloads the ticker data save it in data folder and send it back'''

    BASE_DIR = Path(__file__).resolve().parent.parent
    file_path = BASE_DIR / f"data/{ticker}_{str(start_date)}_{str(end_date)}.csv"
    logger.debug(file_path)

    if os.path.exists(file_path):
        logger.info(f"{file_path}: file exists")
        data = pd.read_csv(file_path, index_col="Date", parse_dates=True)
        return data


    else:
        logger.warning("file does not exists")
        logger.info(f"downloading data from yfinance")

        data = yf.download(
            ticker,
            start=start_date,
            end=end_date,
            progress=False
        )
        data = transform_dataframe(data, ticker)
        data.to_csv(file_path)
        logger.info(f"Data downloaded: and saved in {file_path}")

        return data


# testing the function
get_data_by_ticker("AAPL", '2025-01-01', '2025-02-28')



