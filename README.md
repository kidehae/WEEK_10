Markdown# Brent Crude Oil Quantitative Analysis Pipeline
**Client:** Birhan Energies  
**Analyst:** Meaza Mulatu  
**Institution:** Addis Ababa Science & Technology University  
**Status:** Task 1, Task 2, & Task 3 Complete (Production Full-Stack Application Live)

---

## 📌 Project Overview
This repository contains an advanced full-stack time-series analysis and structural modeling pipeline engineered for **Birhan Energies**. The system quantifies, isolates, and models the definitive impacts of major global geopolitical, economic, and policy-driven shocks on Brent Crude Oil prices from 1987 to 2022.

The architecture combines deterministic financial engineering metrics, a rigorous Bayesian MCMC Change Point Inference framework, an asynchronous Flask API, and an interactive React-based executive dashboard.

---

## 📂 Repository Structure

```text
birhan-energies-brent-analysis/
├── .venv/                      # Isolated python virtual environment
├── data/                       # Structured data directory
│   ├── BrentOilPrices.csv      # Raw continuous timeline index
│   └── events.csv              # Standardized macro-events ledger
├── scripts/                    # Core pipeline execution layer
│   ├── generate_events.py      # Automated event generation script
│   └── bayesian_change_point.py # PyMC / MCMC structural break engine
├── src/                        # Flask API backend core
│   └── app.py                  # API service layer (port 5000)
├── frontend/                   # React web application (Vite, TS, Tailwind v4)
│   ├── src/
│   │   ├── App.tsx             # Interactive dashboard component
│   │   ├── index.css           # Global styles containing Tailwind directives
│   │   └── main.tsx
│   ├── vite.config.ts          # Vite configuration with Tailwind CSS plugin
│   └── package.json
├── results/                    # Exported visual assets & model metrics
│   └── regime_shift_overlay.png # High-resolution posterior trend map
├── taskone.md                  # Comprehensive Task 1 Methodology report
├── tasktwo.md                  # Comprehensive Task 2 Analytical report
└── README.md                   # Current project documentation (This file)
🛠️ Tech Stack & RequirementsBackend EngineLanguage: Python 3.10+Framework: Flask & Flask-CORS (asynchronous REST API)Bayesian Logic: pymc (MCMC sampling), arviz (posterior diagnostics)Data Processing: pandas, numpyFrontend DashboardFramework: React 18+ (Vite, TypeScript)Styling: Tailwind CSS v4.0 (utilizing @tailwindcss/vite compiler integration)Data Visualization: Recharts (responsive charting with custom tooltip overrides)Icons: Lucide-React🚀 Getting Started & ExecutionTo run the complete interactive suite, you will execute both the backend server and the frontend client simultaneously.1. Initialize & Start the Flask BackendOpen a PowerShell terminal, activate your virtual environment, and run the backend API service:PowerShell# Navigate to project root, activate venv, and run
.venv\Scripts\Activate.ps1
python .\src\app.py
Your backend will spin up at http://localhost:5000.2. Launch the React Frontend DashboardOpen a new, separate PowerShell terminal, navigate to the frontend/ directory, and start the development server:PowerShellcd frontend
npm run dev
The Vite bundler will spin up your dashboard instantly at http://localhost:5173. Open this URL in your web browser.🔌 Documented API Endpoints (Flask)The backend provides clean REST endpoints with complete CORS allowances enabled, allowing seamless integration with modern web clients:GET /api/v1/status — Verifies system online status and details pipeline versions.GET /api/v1/prices — Streams historical daily pricing series. Supports downsampling queries (e.g., ?resample=W for weekly, ?resample=M for monthly averages) to optimize network payload transfers.GET /api/v1/events — Delivers the compiled database of 12 critical geopolitical and economic shocks with corresponding historical context.GET /api/v1/model-summary — Outputs the final structural change-point estimations generated during the PyMC MCMC sampling processes.📊 Core Analytical FindingsThe 2005 Paradigm ShiftOur single-switch Bayesian model isolated the most distinct structural breakpoint in modern commodity trading history down to a single week:Detected Shift Point: Week of March 6, 2005Pre-Break Base Mean ($\mu_1$): $21.39 / barrelPost-Break Base Mean ($\mu_2$): $75.73 / barrelStructural Magnitude Impact: A permanent baseline increase of +254.04%.[1987 - March 2005 Regime]       ──>       [Post-March 2005 Regime]
Mean Price: $21.39/barrel                   Mean Price: $75.73/barrel
Statistical Validation: All parameters achieved an $\hat{R}$ (R-hat) convergence value of exactly 1.00, indicating absolute chain convergence and statistical reliability.
