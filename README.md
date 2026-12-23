# Marketing Campaign ROI Analyzer

An interactive analytics app for comparing campaign channels and audience segments.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python generate_data.py
streamlit run app.py
```

## Metrics
- Return on ad spend (ROAS) = attributed revenue / ad spend.
- Click-through rate (CTR) = clicks / impressions.
- Click-to-conversion rate = conversions / clicks.
- Funnel volume from impressions to clicks to conversions.

## Questions this project helps answer
- Which channels generate the most revenue?
- Which channel has the strongest ROAS?
- Where does the funnel lose the most volume?
- Do audience segments behave differently?

## Data note
The included campaign data is synthetic. Revenue attribution and spend are simplified for demonstration; real marketing analysis needs agreed attribution windows, incrementality tests and consistent cost definitions.

## Extensions
Add confidence intervals, A/B test analysis, customer lifetime value and budget allocation scenarios.
