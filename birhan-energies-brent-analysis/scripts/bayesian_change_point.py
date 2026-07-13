import os
# FORCE PYTENSOR TO BYPASS THE C-COMPILER BOTTLENECK
os.environ["PYTENSOR_FLAGS"] = "cxx="

import numpy as np
import pandas as pd
import pymc as pm
import matplotlib.pyplot as plt
import arviz as az

def fix_century(date):
    if pd.isna(date):
        return date
    if date.year > 2026:
        return date.replace(year=date.year - 100)
    return date

def run_bayesian_modeling(filepath, output_dir="results"):
    os.makedirs(output_dir, exist_ok=True)
    print("=== Task 2: Running Bayesian Change Point Detection ===")

    # 1. Load and clean
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'], format='mixed')
    df['Date'] = df['Date'].apply(fix_century)
    df = df.sort_values('Date').reset_index(drop=True)

    # 2. Resample to Weekly to speed up sampling while preserving historical regimes
    df.set_index('Date', inplace=True)
    df_weekly = df['Price'].resample('W').mean().reset_index().dropna()
    print(f"Resampled to {len(df_weekly)} weekly data points for efficient modeling.")

    # Prepare data arrays
    prices = df_weekly['Price'].values
    n_samples = len(prices)
    time_idx = np.arange(n_samples)

    # 3. Formulate PyMC Model
    print("Compiling PyMC Model...")
    with pm.Model() as model:
        # Prior for the change point index (tau) - anywhere in the timeline
        tau = pm.DiscreteUniform("tau", lower=0, upper=n_samples - 1)

        # Priors for the mean oil price before and after the change point
        mu_1 = pm.Normal("mu_1", mu=prices.mean(), sigma=prices.std())
        mu_2 = pm.Normal("mu_2", mu=prices.mean(), sigma=prices.std())

        # Prior for system standard deviation (volatility)
        sigma = pm.HalfNormal("sigma", sigma=prices.std())

        # Switch function logic
        # If time index is less than tau, use mu_1; else use mu_2
        mu_current = pm.math.switch(time_idx < tau, mu_1, mu_2)

        # Normal Likelihood linking our parameters to the observed prices
        likelihood = pm.Normal("y", mu=mu_current, sigma=sigma, observed=prices)

        # 4. Run the MCMC Sampler
        print("Sampling posterior distributions (MCMC). This may take a moment...")
        idata = pm.sample(draws=1000, tune=1000, return_inferencedata=True, random_seed=42)

    # 5. Model Interpretation & Diagnostics
    # 5. Model Interpretation & Diagnostics
    print("\n--- Diagnostic Summary ---")
    summary = az.summary(idata, var_names=["mu_1", "mu_2", "sigma"])
    print(summary)

    # Check for Convergence safely by casting to float values
    r_hats = pd.to_numeric(summary['r_hat'], errors='coerce').values
    if np.all(r_hats < 1.05):
        print("\nConvergence Check: PASSED (All R-hat values are close to 1.0)")
    else:
        print("\nConvergence Check: WARNING (Some parameters did not fully converge. Consider increasing tuning steps.)")

    # Extract the MAP/Mean value of the switch point
    posterior_tau = idata.posterior["tau"].values.flatten()
    mean_tau_idx = int(np.round(np.mean(posterior_tau)))
    change_date = df_weekly.iloc[mean_tau_idx]['Date']
    print(f"\n[Result] Most Probable Change Point Detected: {change_date.strftime('%Y-%m-%d')}")

    # 6. Generate and Save Visualizations
    print("\nGenerating visual reports...")
    
    # Trace Plot
    az.plot_trace(idata, var_names=["mu_1", "mu_2", "sigma"])
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "trace_plots.png"))
    plt.close()

    # Change Point Overlay Plot
    plt.figure(figsize=(12, 6))
    plt.plot(df_weekly['Date'], prices, label="Weekly Average Price", color="lightgray", alpha=0.8)
    
    # Get posterior means for printing expected prices
    mean_mu1 = idata.posterior["mu_1"].mean().values
    mean_mu2 = idata.posterior["mu_2"].mean().values
    
    plt.axvline(change_date, color="crimson", linestyle="--", linewidth=2, 
                label=f"Change Point (Tau): {change_date.strftime('%Y-%m-%d')}")
    
    # Draw regime mean levels
    pre_dates = df_weekly['Date'].iloc[:mean_tau_idx]
    post_dates = df_weekly['Date'].iloc[mean_tau_idx:]
    plt.plot(pre_dates, [mean_mu1] * len(pre_dates), color="blue", linewidth=3, label=f"Pre-regime Mean: ${mean_mu1:.2f}")
    plt.plot(post_dates, [mean_mu2] * len(post_dates), color="green", linewidth=3, label=f"Post-regime Mean: ${mean_mu2:.2f}")

    plt.title("Brent Oil Prices: Bayesian Regime Shift Analysis", fontsize=14)
    plt.xlabel("Year")
    plt.ylabel("USD per Barrel")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig(os.path.join(output_dir, "regime_shift_overlay.png"))
    plt.close()
    
    print(f"Success! Visualizations saved to the '{output_dir}/' folder.")

if __name__ == "__main__":
    target_path = 'data/raw/BrentOilPrices.csv'
    if not os.path.exists(target_path):
        target_path = 'data/brent_prices.csv'
        
    run_bayesian_modeling(target_path)