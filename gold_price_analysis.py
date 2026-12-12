from pathlib import Path
import json
import pandas as pd
BASE=Path(__file__).resolve().parent
OUT=BASE/"output"
def main():
    OUT.mkdir(exist_ok=True)
    x=pd.read_csv(BASE/"Gold Price.csv")
    x.columns=x.columns.astype(str).str.strip().str.lower().str.replace(r"[^a-z0-9]+","_",regex=True).str.strip("_")
    x["date"]=pd.to_datetime(x["date"],format="%m/%d/%Y",errors="coerce")
    for c in ["price","open","high","low","volume"]: x[c]=pd.to_numeric(x[c],errors="coerce")
    x=x.drop_duplicates().sort_values("date")
    x.to_csv(OUT/"Gold_Price_Cleaned.csv",index=False,date_format="%Y-%m-%d")
    x.to_excel(OUT/"Gold_Price_Cleaned.xlsx",index=False)
    rows=[{"date":r.date.strftime("%Y-%m-%d"),**{c:(None if pd.isna(getattr(r,c)) else float(getattr(r,c))) for c in ["price","open","high","low","volume"]}} for r in x.itertuples(index=False) if pd.notna(r.date)]
    (OUT/"gold_price_dashboard.json").write_text(json.dumps({"records":rows}),encoding="utf-8")
    (OUT/"data_quality_report.txt").write_text(f"Rows: {len(x)}\\nMissing values:\\n{x.isna().sum()}\\n\\n{x.describe()}",encoding="utf-8")
    print("Dashboard data refreshed.")
if __name__=="__main__": main()
