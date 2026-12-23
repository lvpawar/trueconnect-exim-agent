# Trueconnect EXIM AI Assistant

FastAPI starter app for an India-based import-export business.

## Modules
- EXIM question assistant (Groq-powered when `GROQ_API_KEY` is configured)
- Export cost calculator
- Shipment documentation checklist
- Buyer/supplier lead screening score

## Run locally
`pip install -r requirements.txt`
Copy `.env.example` to `.env` and add your Groq key if desired.
`uvicorn app:app --reload`
Open http://127.0.0.1:8000

## Render
Create a **Python 3 Web Service** connected to this repository.
Build: `pip install -r requirements.txt`
Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`
Add `GROQ_API_KEY` as an Environment Variable for real AI responses.

## Limitations
This starter does not include a live buyer database, live tariffs, freight quotes or automatic government-portal integration. It does not submit forms, contact buyers or book shipments. Verify HS codes, licences, duties and destination requirements with official authorities and qualified professionals.
