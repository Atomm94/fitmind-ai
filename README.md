# fitmind-ai
Python FastAPI service that powers AI fitness recommendations for FitMind using sentence-transformers for semantic similarity matching.

## Tech Stack
Python · FastAPI · sentence-transformers · Pydantic · Uvicorn · Docker

## Features
- Semantic fitness recommendations via sentence-transformer embeddings
- REST API with FastAPI + Pydantic validation
- Dockerised for easy deployment

## Related
[fitmind-server](https://github.com/Atomm94/fitmind-server) — NestJS GraphQL backend

## Getting Started
```bash
# Docker
docker build -t fitmind-ai . && docker run -p 8000:8000 fitmind-ai

# Local
pip install -r requirements.txt
uvicorn app.main:app --reload
```