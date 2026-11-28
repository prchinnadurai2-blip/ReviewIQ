# ReviewIQ – AI-Powered Customer Product Review Analyzer

## About the Project

ReviewIQ is a Python-based web application that analyses customer product reviews and classifies them into Positive, Negative, and Neutral categories.

It helps users understand customer opinions without manually reading every review.

## Objectives

- Analyse customer product reviews automatically.
- Identify positive, negative, and neutral feedback.
- Display review analysis results.
- Help businesses understand customer opinions.

## Features

- Enter product reviews manually.
- Upload customer reviews using a CSV file.
- Classify reviews by sentiment.
- Display total positive, negative, and neutral reviews.
- Show an easy-to-understand analysis dashboard.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Pandas
- VADER Sentiment Analysis

## Project Structure

```text
ReviewIQ/
│
├── app.py
├── requirements.txt
├── Procfile
│
└── templates/
    └── index.html
```

## How to Run the Project

1. Install Python.
2. Install the required libraries:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python app.py
```

4. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. Enter customer reviews or upload a CSV file.
2. The Python program analyses the review text.
3. VADER calculates the sentiment score.
4. Reviews are classified as Positive, Negative, or Neutral.
5. Results are displayed on the website.

## Future Enhancements

- Tamil language review analysis.
- Product comparison.
- More detailed customer feedback analysis.
- Improved review summaries and visual reports.

## Conclusion

ReviewIQ helps users understand customer feedback through simple sentiment analysis and an easy-to-use website.
