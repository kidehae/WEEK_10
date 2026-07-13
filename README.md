Markdown# Brent Crude Oil Quantitative Analysis Pipeline
**Client:** Birhan Energies  
**Analyst:** Meaza Mulatu  
**Institution:** Addis Ababa Science & Technology University  
**Status:** Task 1 & Task 2 Complete (Production Baseline Established)

---

## 📌 Project Overview
This repository contains an advanced time-series analysis and structural modeling pipeline engineered for **Birhan Energies**. The objective is to quantify, isolate, and model the definitive impacts of major global geopolitical, economic, and policy-driven shocks on Brent Crude Oil prices spanning from 1987 to the present.

The architecture combines deterministic financial engineering metrics with a rigorous Bayesian MCMC Change Point Inference framework to provide decision-makers with crisp, data-backed insights into regime shifts and market volatility.

---

## 📂 Repository Structure

```text
birhan-energies-brent-analysis/
├── .venv/                      # Isolated virtual environment
├── data/                       # Structured data directory
│   ├── BrentOilPrices.csv      # Raw continuous timeline index
│   └── events.csv              # Standardized macro-events ledger
├── scripts/                    # Core pipeline execution layer
│   ├── generate_events.py      # Automated event generation script
│   └── bayesian_change_point.py # PyMC / MCMC structural break engine
├── results/                    # Exported visual assets & model metrics
│   └── regime_shift_overlay.png # High-resolution posterior trend map
├── taskone.md                  # Comprehensive Task 1 Methodology report
├── tasktwo.md                  # Comprehensive Task 2 Analytical report
└── README.md                   # Current project documentation
🛠️ Tech Stack & RequirementsLanguage: Python 3.10+Environment Execution: Windows PowerShell / BashCore Dependencies:pymc: Probabilistic programming engine for MCMC samplingarviz: Bayesian model exploratory analysis and data visualizationspandas / numpy: Matrix manipulation and data-frame cleaningmatplotlib / seaborn: Analytical plotting🚀 Getting Started & Execution1. Initialize Your EnvironmentClone the repository and activate your isolated Python virtual environment:PowerShell# Windows PowerShell
.venv\Scripts\Activate.ps1
2. Generate the Historical Events DatabaseRun the automated script to build your standardized events file (data/events.csv) compiled in Task 1:PowerShellpython .\scripts\generate_events.py
3. Run the Bayesian Change Point EngineExecute the PyMC Markov Chain Monte Carlo (MCMC) sampler to perform Task 2 structural break detection:PowerShellpython .\scripts\bayesian_change_point.py
📊 Core Analytical FindingsThe 2005 Paradigm ShiftOur single-switch Bayesian model isolated the most distinct structural breakpoint in modern commodity trading history down to a single week:Detected Shift Point: Week of March 6, 2005Pre-Break Base Mean ($\mu_1$): $21.39 / barrelPost-Break Base Mean ($\mu_2$): $75.73 / barrelStructural Magnitude Impact: A permanent baseline increase of +254.04%.[1987 - March 2005 Regime]       ──>       [Post-March 2005 Regime]
Mean Price: $21.39/barrel                   Mean Price: $75.73/barrel
Statistical Validation: All parameters achieved an $R_{hat}$ value of exactly 1.00, indicating absolute chain convergence and statistical reliability.Core DriversThis permanent transition from a $20 pricing baseline to a $75 floor was driven by the 2000s Commodities Boom, caused by the sudden industrial scaling of emerging economies (China/India) colliding directly with tight global spare production margins and post-2003 Iraq War structural risk premiums.🔮 Roadmap & Upcoming Implementations[x] Task 1: Pipeline Design, Structural Data Normalization, and Event Mapping.[x] Task 2: Bayesian Change Point Modeling via PyMC, MCMC Diagnostic Profiling.[ ] Task 3: Building an asynchronous Python Flask REST API to securely stream clean time-series data and model summaries.[ ] Task 4: Engineering an interactive web-based React dashboard powered by TypeScript and Tailwind CSS to display change points and dynamic charts.
