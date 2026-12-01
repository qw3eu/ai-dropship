# AI Dropshipping Product Scout

A beginner-friendly starter app for evaluating dropshipping product ideas.

## Features
- Enter supplier, shipping, selling-price and estimated advertising costs.
- Calculate estimated profit per sale and profit margin.
- Create a transparent, rule-based opportunity score from demand, competition, visual appeal and problem-solving value.
- Use a validation checklist before committing money.

## Run locally

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the app:

```bash
streamlit run app.py
```

## Important limitations

This is an early prototype. It does not connect to supplier platforms, scrape product listings, generate AI predictions, or place orders. The score is a simple heuristic based on user-entered estimates, not a guarantee of sales or profit.

## Next development ideas
- Add an optional LLM integration for product research summaries.
- Import product data from CSV.
- Save and compare product evaluations.
- Add supplier, delivery, return-rate and payment-fee inputs.
