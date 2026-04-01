# Demo API Project

Simple FastAPI example with health and greeting endpoints.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

## Endpoints

- **GET /health** → returns service status
- **GET /greet?name=YourName** → returns greeting message

Example:

```
http://127.0.0.1:8000/greet?name=Shiva
```
