# ValidAir — Cleanroom Environmental Monitoring & Validation

A local monitoring dashboard for cleanroom environmental records. It reads timestamped sensor data, applies configurable warning/alarm bands, plots trends, and exports an exception log. The included data is simulated.

## Run on Windows
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Features
- Temperature, relative humidity and room differential-pressure trends.
- Configurable warning and alarm limits.
- Exception classification and CSV export.
- Sample sensor dataset for demonstration.

## Validation boundary
This is a prototype dashboard, not a validated GMP electronic-record system. It does not provide 21 CFR Part 11 controls, calibrated sensor integration, electronic signatures, or validated HEPA integrity testing. Use approved instruments and qualified validation procedures in regulated environments.