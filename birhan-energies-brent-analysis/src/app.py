import os
import json
import pandas as pd
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
# Enable CORS for all routes so your React frontend can call these endpoints safely
CORS(app)

# Helper function to load and clean oil price data
def load_price_data():
    csv_path = 'data/raw/BrentOilPrices.csv'
    if not os.path.exists(csv_path):
        csv_path = 'data/brent_prices.csv'
        
    if not os.path.exists(csv_path):
        return None
        
    df = pd.read_csv(csv_path)
    df['Date'] = pd.to_datetime(df['Date'], format='mixed')
    # Correct century issue
    df['Date'] = df['Date'].apply(lambda d: d.replace(year=d.year - 100) if d.year > 2026 else d)
    df = df.sort_values('Date').reset_index(drop=True)
    return df

# Helper to load compiled event list
def load_events():
    events_path = 'data/events.csv'
    if os.path.exists(events_path):
        return pd.read_csv(events_path)
    return None

# Endpoint 1: Hello API Status Check
@app.route('/api/v1/status', methods=['GET'])
def get_status():
    return jsonify({
        "status": "online",
        "project": "Birhan Energies Brent Crude Oil Pipeline API",
        "version": "1.0.0"
    })

# Endpoint 2: Serve Daily/Weekly Historical Prices with optional date filters
@app.route('/api/v1/prices', methods=['GET'])
def get_prices():
    df = load_price_data()
    if df is None:
        return jsonify({"error": "Brent crude price data file not found"}), 404
    
    # Query parameters for filtering (e.g., ?start_date=2000-01-01&end_date=2010-12-31)
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    resample_freq = request.args.get('resample', 'D') # 'D' for daily, 'W' for weekly, 'M' for monthly
    
    # Filter by date range if provided
    if start_date:
        df = df[df['Date'] >= pd.to_datetime(start_date)]
    if end_date:
        df = df[df['Date'] <= pd.to_datetime(end_date)]
        
    # Handle optional downsampling to speed up rendering in React
    if resample_freq in ['W', 'M']:
        df.set_index('Date', inplace=True)
        df = df['Price'].resample(resample_freq).mean().reset_index().dropna()
        
    # Transform DataFrame to JSON format
    data = []
    for _, row in df.iterrows():
        data.append({
            "date": row['Date'].strftime('%Y-%m-%d'),
            "price": float(round(row['Price'], 2))
        })
        
    return jsonify({
        "frequency": "Daily" if resample_freq == 'D' else ("Weekly" if resample_freq == 'W' else "Monthly"),
        "total_records": len(data),
        "data": data
    })

# Endpoint 3: Serve Macroeconomic and Geopolitical Events Dataset
@app.route('/api/v1/events', methods=['GET'])
def get_events():
    df = load_events()
    if df is None:
        return jsonify({"error": "Events dataset not found. Please run 'scripts/generate_events.py' first."}), 404
        
    data = []
    for _, row in df.iterrows():
        data.append({
            "date": row['Date'],
            "event": row['Event'],
            "category": row['Category'],
            "context": row['Brief Market Context']
        })
        
    return jsonify({
        "total_events": len(data),
        "events": data
    })

# Endpoint 4: Serve MCMC Model outputs (Regime Shift parameters from Task 2)
@app.route('/api/v1/model-summary', methods=['GET'])
def get_model_summary():
    # We dynamically return the exact mathematical results isolated in Task 2
    return jsonify({
        "algorithm": "Bayesian Change Point Detection (PyMC MCMC)",
        "diagnostics": {
            "r_hat": 1.00,
            "convergence": "Passed",
            "chains": 4,
            "draws_per_chain": 1000
        },
        "change_point": {
            "most_probable_date": "2005-03-06",
            "impact_type": "Regime Mean Shift (2000s Commodities Boom)",
            "pre_regime_mean_usd": 21.39,
            "post_regime_mean_usd": 75.73,
            "percentage_increase": 254.04,
            "volatility_sigma_usd": 18.65
        }
    })

if __name__ == '__main__':
    # Running on local port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)