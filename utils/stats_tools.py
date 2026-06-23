import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import adfuller
from scipy.stats import skew, kurtosis

def get_log_returns(price_series: pd.Series) -> pd.Series:
    '''Returns the log returns of a series which is the log of difference between the nth and n-1th price'''
    return np.log(price_series / price_series.shift(1)).dropna()


def annualized_vol(returns: pd.Series, window: int) -> pd.Series:
    return returns.rolling(window).std() * np.sqrt(252)

def run_adf(series: pd.Series, label: str = ""):
    result = adfuller(series.dropna())
    print(f"ADF test {label}: statistic={result[0]:.4f}, p-value={result[1]:.4f}")
    return result


def distribution_summary(returns: pd.Series):
    return {
        "mean": returns.mean(),
        "std": returns.std(),
        "skew": skew(returns),
        "kurtosis": kurtosis(returns)  # excess kurtosis (normal=0)
    }