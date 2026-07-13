
# Task 1: Laying the Foundation for Analysis
**Analyst:** Meaza Mulatu  
**Institution:** Addis Ababa Science & Technology University  
**Client:** Birhan Energies  
**Date:** July 13, 2026  

---

## 1. Planned Data Analysis Workflow

To systematically analyze the impact of geopolitical and economic shocks on Brent oil prices, Birhan Energies will execute a 5-step structured pipeline:


```

[1. Data Ingestion & Correction] ──> [2. Exploratory Data Profiling] ──> [3. Statistical Properties Testing] ──> [4. Bayesian Change Point Modeling] ──> [5. Causal Mapping]

```

### Step 1: Data Ingestion & Time-Normalization
* **Action:** Load raw data from `BrentOilPrices.csv`. Parse timestamps flexibly using mixed-format parsing to account for varying formats (such as `%d-%b-%y` and `%b %d, %Y`). 
* **Correction:** Scan for century rollover anomalies where dates prior to 2000 might accidentally get parsed into future years (e.g., 1987 parsed as 2087). Apply a mapping function to shift any year greater than 2026 back by 100 years.
* **Sorting:** Sort chronology ascending to maintain sequential integrity.

### Step 2: Exploratory Data Profiling (EDA)
* **Visual Baseline:** Plot the raw Brent price index over its entire chronological span (1987–2022) to visually isolate historic macro-cycles (e.g., the 2008 crash, the 2020 pandemic collapse).
* **Moving Averages:** Apply 50-day and 200-day simple moving averages (SMA) to differentiate underlying structural trends from daily high-frequency market noise.
* **Return Calculations:** Convert raw price series to daily log returns:
  $$\text{Log Return}_t = \ln(\text{Price}_t) - \ln(\text{Price}_{t-1})$$
  This conversion normalizes variance and is vital for studying volatility clustering.

### Step 3: Statistical Properties Testing
* **Stationarity Test:** Execute the Augmented Dickey-Fuller (ADF) unit root test. If $p \ge 0.05$, the series is non-stationary, verifying that standard regression models will result in spurious regressions.
* **Volatility Analysis:** Plot log returns to locate structural periods of market panic (high-variance clusters) versus stable regulatory environments (low-variance clusters).

### Step 4: Bayesian Change Point Modeling (PyMC)
* **Model Formulation:** Implement a single switch-point model in PyMC to locate a structural change-point ($\tau$).
* **Priors:** Define a discrete uniform prior over the entire index range for $\tau$. Establish normal priors for the before-change mean ($\mu_1$) and after-change mean ($\mu_2$).
* **Inference:** Run MCMC sampling using `pymc.sample()` to draw posterior distributions for $\tau$, $\mu_1$, and $\mu_2$.

### Step 5: Post-Hoc Causal Alignment & Reporting
* **Overlap Analysis:** Compare the posterior distribution of $\tau$ against the compiled historical events dataset. 
* **Quantification:** Where an overlapping event is identified, calculate and report the exact magnitude change:
  $$\Delta\% = \frac{\mu_2 - \mu_1}{\mu_1} \times 100$$

---

## 2. Structured Geopolitical & Economic Events Dataset

The table below catalogs 12 high-impact events compiled for correlation mapping. This is saved as `data/events.csv`:

| Date | Event | Category | Brief Market Context |
| :--- | :--- | :--- | :--- |
| **02-Aug-1990** | Gulf War Begins | Conflict | Iraq's invasion of Kuwait disrupted Gulf supply, triggering a rapid price spike. |
| **11-Sep-2001** | 9/11 Terrorist Attacks | Geopolitical | Drastic fall in global aviation demand; structural change in security. |
| **15-Sep-2008** | Lehman Brothers Collapse | Economic | Triggered the Global Financial Crisis, leading to rapid global demand destruction. |
| **15-Mar-2011** | Arab Spring Outbreak | Conflict | Widespread Middle East protests raised regional risk premiums. |
| **27-Nov-2014** | OPEC Thanksgiving Meeting | OPEC Policy | OPEC chose not to cut output despite a global supply glut, causing a price crash. |
| **30-Nov-2016** | Vienna OPEC Accord | OPEC Policy | First coordinated production cuts since 2008 to support crashing prices. |
| **08-May-2018** | US Withdraws from JCPOA | Sanctions | Re-imposed severe sanctions on Iranian crude exports, tightening global supply. |
| **14-Sep-2019** | Abqaiq Drone Attacks | Conflict | Knocked out 5.7 million barrels per day (5% of global supply) of Saudi capacity. |
| **06-Mar-2020** | Saudi-Russia Price War | OPEC Policy | Breakup of initial OPEC+ talks led to competitive price slashing. |
| **11-Mar-2020** | WHO COVID-19 Declaration | Economic | Global industrial lockdowns led to a dramatic and historic collapse in fuel demand. |
| **12-Apr-2020** | Historic OPEC+ Output Cut | OPEC Policy | Unprecedented agreement to slash production by 9.7M bpd to stabilize markets. |
| **24-Feb-2022** | Russian Invasion of Ukraine | Conflict | Mass western sanctions on Russian energy caused extreme prices and reshaped supply lines. |

---

## 3. Assumptions and Limitations

* **Correlation vs. Causal Inference:** Finding a statistical structural change point matching a specific timestamp tells us that the statistical distribution changed at that moment. It does not mathematically prove that the events occurring at that time were the sole causal agents. Unobserved confounding variables—such as underlying global market liquidity, micro-changes in transport efficiency, and shifting credit access—can operate simultaneously. Thus, results are framed as *probabilistic associations* rather than absolute direct linear causes.
* **Single Change-Point Assumption:** The baseline PyMC model assumes exactly *one* major switch point ($\tau$). Since the Brent price dataset covers over three decades, the model will inherently hone in on the single most mathematically extreme shift in the entire history (the structural break in 2005). Analyzing multiple historical cycles requires future extensions like multi-switch models or Markov-Regime Switching.
* **Omitted Variable Bias:** The price of crude oil is dictated by a massive matrix of global variables (e.g., shipping freight rates, storage utilization, central bank interest rates, and local pipeline disruptions). Our basic model simplifies this complexity to look only at the time index and USD price, meaning we must rely on post-hoc qualitative correlation to interpret findings.

---

## 4. Understanding the Change Point Model

* **Purpose:** Financial markets rarely change gradually. Major events cause overnight structural breaks (shifts in trading regimes, sudden floor collapses, or unexpected price caps). Change point models allow analysts to find the exact point in time when the underlying parameters (mean, variance) of the time-series shifted.
* **Expected Outputs:**
  1. **$\tau$ (Switch Point):** A probability distribution over indices, showing when the change occurred.
  2. **$\mu_1$ & $\mu_2$:** The expected mean price of Brent oil before and after the identified change point.
  3. **$\sigma$ (Volatility):** The standard deviation representing market uncertainty.
* **Model Limitations:** The model assumes the transition is instantaneous. In reality, some events (such as slow-building economic sanctions or cumulative production phase-ins) cause gradual shifts over weeks rather than a sudden single-day change.

