import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import scipy.stats as stats

def plot_returns_timeseries(returns: pd.Series, ticker: str) -> None:
    '''This functions plots the returns vs the date. We explicilty multiply the series by 100 to convert it to %'''
    returns = returns * 100
    plt.figure(figsize=(11, 5), dpi=100)
    plt.plot(returns, color='#1f77b4', linewidth=1.5, alpha=0.85, label=f'{ticker} Daily Return')
    plt.axhline(0, color='black', linestyle='--', linewidth=0.8, alpha=0.5)
    plt.title(f'{ticker} Percentage Returns Over Time', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Date', fontsize=11, fontweight='medium', labelpad=10)
    plt.ylabel('Returns (%)', fontsize=11, fontweight='medium', labelpad=10)
    plt.grid(True, linestyle=':', alpha=0.6, color='gray')
    plt.xticks(rotation=15)
    ax = plt.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.show()


def plot_returns_distribution(returns: pd.Series, ticker: str) -> None:
    '''This function plots the distribution of the returns'''
    returns = returns.dropna()
    plt.figure(figsize=(10, 6), dpi=100)
    n, bins, patches = plt.hist(returns, bins='fd', density=True, color='#2b5c8f', alpha=0.6, edgecolor='white', linewidth=0.5, label='Actual Returns')
    
    mu, std = returns.mean(), returns.std()
    x = np.linspace(returns.min(), returns.max(), 100)
    plt.plot(x, stats.norm.pdf(x, mu, std), color='#e05638', linewidth=2, label=f'Normal Dist ($\mu$={mu:.4f}, $\sigma$={std:.4f})')
    
    plt.axvline(mu, color='#e05638', linestyle='--', linewidth=1, alpha=0.8)
    plt.axvline(0, color='black', linestyle='-', linewidth=0.8, alpha=0.5)
    
    plt.title(f'{ticker} Returns Distribution vs. Normal Curve', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Daily Return', fontsize=11, labelpad=10)
    plt.ylabel('Density', fontsize=11, labelpad=10)
    plt.legend(frameon=True, facecolor='white', edgecolor='none')
    plt.grid(True, linestyle=':', alpha=0.5, color='gray')
    
    ax = plt.gca()
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    plt.tight_layout()
    plt.show()
    