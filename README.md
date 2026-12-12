# Gold Price Analytics Dashboard

Interactive historical gold-market dashboard modeled on the project structure of the supplied reference repository. Built with Python, Pandas, HTML, CSS, JavaScript and Chart.js.

## Features
- Latest price, period high/low, average price and record count KPI cards
- Gold price history, OHLC comparison and trading-volume charts
- Monthly average price chart
- Date range controls and quick filters (all time, 1 year, 3 years)
- Cleaned CSV, Excel workbook and data-quality report

## Project layout
- `Gold Price.csv` — original data
- `gold_price_analysis.py` — data cleaning and dashboard-data generator
- `dashboard/` — HTML, CSS and JavaScript dashboard
- `output/` — cleaned data and JSON used by the dashboard

## Run in VS Code
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python gold_price_analysis.py
python -m http.server 8000
```
Open http://localhost:8000/dashboard/ in your browser. Chart.js is loaded from a CDN, so internet access is needed for the charts.

## Push to GitHub
Create an empty repository, then run:
```bash
git init
git add .
git commit -m "Build gold price analytics dashboard"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## Data handling
The source dataset has 2,227 rows and six columns: Date, Price, Open, High, Low and Volume. Dates are parsed as month/day/year. Exact duplicate rows are removed; zero-volume records are preserved. Missing values and quality checks are reported rather than silently imputed.
