

import pandas as pd
import numpy as np
from statsmodels.tsa.stattools import adfuller

def fix_century(date):
    """Corrects 2-digit year parsing errors if any exist."""
    if pd.isna(date):
        return date
    if date.year > 2026:
        return date.replace(year=date.year - 100)
    return date

def analyze_brent_properties(filepath):
    print("=== Birhan Energies: Time Series Property Analysis ===")
    
    # 1. Load and parse data with a fallback for mixed/alternative formats
    df = pd.read_csv(filepath)
    
    # Let pandas infer the format dynamically to handle both "20-May-87" and "Apr 22, 2020"
    df['Date'] = pd.to_datetime(df['Date'], format='mixed')
    df['Date'] = df['Date'].apply(fix_century)
    df = df.sort_values('Date').reset_index(drop=True)
    
    # 2. Calculate Log Returns for Volatility Analysis
    df['Log_Price'] = np.log(df['Price'])
    df['Log_Return'] = df['Log_Price'].diff()
    
    print(f"Data Date Range: {df['Date'].min().strftime('%Y-%m-%d')} to {df['Date'].max().strftime('%Y-%m-%d')}")
    print(f"Total trading days observed: {len(df)}")
    
    # 3. Stationarity Testing via Augmented Dickey-Fuller
    print("\n--- Running Stationarity Tests ---")
    
    # Test on Raw Price
    raw_adf = adfuller(df['Price'].dropna())
    print(f"Raw Price ADF Statistic: {raw_adf[0]:.4f}")
    print(f"Raw Price p-value: {raw_adf[1]:.4f}")
    print("Result: " + ("Stationary" if raw_adf[1] < 0.05 else "Non-Stationary (Has a strong trend)"))
    
    # Test on Log Returns
    return_adf = adfuller(df['Log_Return'].dropna())
    print(f"\nLog Returns ADF Statistic: {return_adf[0]:.4f}")
    print(f"Log Returns p-value: {return_adf[1]:.4f}")
    print("Result: " + ("Stationary" if return_adf[1] < 0.05 else "Non-Stationary"))
    
    print("\n--- Modeling Implications ---")
    print("Because the raw price series is non-stationary, directly fitting stationary baseline models will yield spurious results.")
    print("The switch-point model should look for structural breaks in either structural trend layers or direct regime shifts.")

if __name__ == "__main__":
    import os
    # Adjusted path based on your terminal traceback
    target_path = 'data/raw/BrentOilPrices.csv'
    if not os.path.exists(target_path):
        # Fallback to standard data directory if raw is missing
        target_path = 'data/brent_prices.csv'
        
    try:
        analyze_brent_properties(target_path)
    except Exception as e:
        print(f"\n[!] Error running script: {e}")