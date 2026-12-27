import os
from datetime import date
from flask import Flask, render_template, request, flash, redirect, url_for
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "sales_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "models", "product_demand_model.pkl")
RESULTS_PATH = os.path.join(BASE_DIR, "results", "model_comparison.csv")

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "product-demand-dev-key")

df = pd.read_csv(DATA_PATH)
model = joblib.load(MODEL_PATH)
results_df = pd.read_csv(RESULTS_PATH)

def chart_data():
    category = (df.groupby("Category", as_index=False)["Demand"].mean()
                  .sort_values("Demand", ascending=False))
    season = (df.groupby("Seasonality", as_index=False)["Demand"].mean())
    promotion = (df.groupby("Promotion", as_index=False)["Demand"].mean())
    return {
        "category_labels": category["Category"].tolist(),
        "category_values": [round(float(x), 2) for x in category["Demand"]],
        "season_labels": season["Seasonality"].tolist(),
        "season_values": [round(float(x), 2) for x in season["Demand"]],
        "promotion_labels": ["No Promotion" if int(x) == 0 else "Promotion" for x in promotion["Promotion"]],
        "promotion_values": [round(float(x), 2) for x in promotion["Demand"]],
    }

@app.context_processor
def inject_globals():
    return {"today": date.today().isoformat()}

@app.route("/")
def index():
    metrics = {
        "records": f"{len(df):,}",
        "products": df["Product ID"].nunique(),
        "stores": df["Store ID"].nunique(),
        "avg_demand": f'{df["Demand"].mean():.1f}',
    }
    return render_template("dashboard.html", metrics=metrics, preview=df.head(8).to_dict("records"))

@app.route("/insights")
def insights():
    return render_template("analysis.html", charts=chart_data(),
                           category_summary=(df.groupby("Category")["Demand"].agg(["mean","median","count"])
                                             .round(2).reset_index().to_dict("records")))

@app.route("/model-performance")
def model_performance():
    ordered = results_df.sort_values("RMSE", ascending=True)
    best = ordered.iloc[0].to_dict()
    rows = ordered.to_dict("records")
    return render_template("model_performance.html", rows=rows, best=best)

@app.route("/predict", methods=["GET", "POST"])
def predict():
    options = {
        "stores": sorted(df["Store ID"].dropna().unique().tolist()),
        "products": sorted(df["Product ID"].dropna().unique().tolist()),
        "categories": sorted(df["Category"].dropna().unique().tolist()),
        "regions": sorted(df["Region"].dropna().unique().tolist()),
        "weather": sorted(df["Weather Condition"].dropna().unique().tolist()),
        "seasons": sorted(df["Seasonality"].dropna().unique().tolist()),
    }
    defaults = {
        "price": float(df["Price"].median()),
        "competitor_price": float(df["Competitor Pricing"].median()),
        "discount": float(df["Discount"].median()),
    }
    prediction_result = None
    submitted = {
        "store": options["stores"][0],
        "product": options["products"][0],
        "category": options["categories"][0],
        "region": options["regions"][0],
        "weather": options["weather"][0],
        "season": options["seasons"][0],
        "promotion": "0",
        "epidemic": "0",
        "forecast_date": date.today().isoformat(),
        **defaults,
    }

    if request.method == "POST":
        try:
            submitted = {
                "store": request.form["store"],
                "product": request.form["product"],
                "category": request.form["category"],
                "region": request.form["region"],
                "weather": request.form["weather"],
                "season": request.form["season"],
                "promotion": request.form["promotion"],
                "epidemic": request.form["epidemic"],
                "forecast_date": request.form["forecast_date"],
                "price": float(request.form["price"]),
                "competitor_price": float(request.form["competitor_price"]),
                "discount": float(request.form["discount"]),
            }
            if min(submitted["price"], submitted["competitor_price"], submitted["discount"]) < 0:
                raise ValueError("Price, competitor price and discount must be zero or greater.")
            if submitted["discount"] > 100:
                raise ValueError("Discount cannot exceed 100%.")

            forecast_date = pd.Timestamp(submitted["forecast_date"])
            input_data = pd.DataFrame([{
                "Store ID": submitted["store"],
                "Product ID": submitted["product"],
                "Category": submitted["category"],
                "Region": submitted["region"],
                "Price": submitted["price"],
                "Discount": submitted["discount"],
                "Weather Condition": submitted["weather"],
                "Promotion": int(submitted["promotion"]),
                "Competitor Pricing": submitted["competitor_price"],
                "Seasonality": submitted["season"],
                "Epidemic": int(submitted["epidemic"]),
                "Year": forecast_date.year,
                "Month": forecast_date.month,
                "Day": forecast_date.day,
                "DayOfWeek": forecast_date.dayofweek,
            }])
            predicted = float(model.predict(input_data)[0])
            predicted = max(0, predicted)
            revenue = predicted * submitted["price"] * (1 - submitted["discount"] / 100)
            prediction_result = {
                "demand": round(predicted),
                "revenue": revenue,
                "price_difference": submitted["price"] - submitted["competitor_price"],
                "input_rows": input_data.to_dict("records"),
                "product": submitted["product"],
                "category": submitted["category"],
                "store": submitted["store"],
                "region": submitted["region"],
                "forecast_date": forecast_date.strftime("%B %d, %Y"),
                "promotion": int(submitted["promotion"]),
            }
        except Exception as exc:
            flash(f"Prediction could not be generated: {exc}", "danger")

    return render_template("prediction.html", options=options, defaults=defaults,
                           values=submitted, result=prediction_result)

@app.route("/about")
def about():
    return render_template("about.html")

@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
