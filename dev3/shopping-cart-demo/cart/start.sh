#!/usr/bin/env bash
set -euo pipefail

# Start FastAPI (Cart API) on 5001
python -m uvicorn api:app --host 0.0.0.0 --port 5001 &

# Start Streamlit UI on 8501
export STREAMLIT_SERVER_PORT=8501
export STREAMLIT_SERVER_HEADLESS=true
export STREAMLIT_BROWSER_GATHER_USAGE_STATS=false
export CART_API_BASE=http://localhost:5001
streamlit run app.py
