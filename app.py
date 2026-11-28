from flask import Flask, render_template, request
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()


def analyse_sentiment(review):
    score = analyzer.polarity_scores(str(review))["compound"]
    if score >= 0.05:
        return "Positive"
    if score <= -0.05:
        return "Negative"
    return "Neutral"


@app.route("/", methods=["GET", "POST"])
def home():
    results = []
    total = positive = negative = neutral = 0
    error = None

    if request.method == "POST":
        reviews = []
        typed_reviews = request.form.get("reviews", "").strip()
        uploaded_file = request.files.get("file")

        if uploaded_file and uploaded_file.filename:
            try:
                df = pd.read_csv(uploaded_file)
                if df.empty or len(df.columns) == 0:
                    error = "The CSV file is empty."
                else:
                    review_column = next(
                        (col for col in df.columns
                         if str(col).strip().lower() in ("review", "reviews")),
                        df.columns[0]
                    )
                    reviews = df[review_column].dropna().astype(str).tolist()
            except Exception:
                error = "Could not read the CSV file. Please check its format."
        elif typed_reviews:
            reviews = [line.strip() for line in typed_reviews.splitlines()
                       if line.strip()]
        else:
            error = "Please enter reviews or upload a CSV file."

        if reviews and not error:
            for review in reviews:
                results.append({
                    "review": review,
                    "sentiment": analyse_sentiment(review)
                })

            total = len(results)
            positive = sum(item["sentiment"] == "Positive" for item in results)
            negative = sum(item["sentiment"] == "Negative" for item in results)
            neutral = sum(item["sentiment"] == "Neutral" for item in results)

    return render_template(
        "index.html",
        results=results,
        total=total,
        positive=positive,
        negative=negative,
        neutral=neutral,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
