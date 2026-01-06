# Bowling Assistant API

Python backend for the Bowling Assistant App.

## Setup
pip install -r requirements.txt

## Run
uvicorn app.main:app --reload

## Endpoint
POST /analyze
multipart/form-data
field: video
