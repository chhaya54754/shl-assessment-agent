# SHL Assessment Recommender

## Setup

```bash
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Run Scraper

```bash
python scraper.py
```

## Create Vector Store

```bash
python retriever.py
```

## Run FastAPI

```bash
uvicorn app:app --reload
```

Open:
http://127.0.0.1:8000/docs
