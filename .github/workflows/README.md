# Task Tracker API

A small REST API for managing tasks, built with Python and FastAPI. It has automated tests, runs in a Docker container, and uses a GitHub Actions CI/CD pipeline that tests the code and publishes a Docker image on every push.

## Tools used

Python, FastAPI, SQLite, pytest, Docker, Git/GitHub, GitHub Actions, GitHub Container Registry

## Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | /health | Health check |
| POST | /tasks | Create a task |
| GET | /tasks | List all tasks |
| GET | /tasks/{id} | Get one task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |

Interactive API docs are available at `/docs` when the app is running.

## Run locally

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000/docs

## Run the tests

```
pytest
```

## Run with Docker

```
docker build -t task-tracker-api .
docker run -p 8000:8000 task-tracker-api
```

Or pull the published image:

```
docker run -p 8000:8000 ghcr.io/lakshmiprasanna1821/task-tracker-api:latest
```

## CI/CD pipeline

On every push to `main`, GitHub Actions:
1. Installs the dependencies and runs the pytest test suite.
2. If the tests pass, builds the Docker image and pushes it to GitHub Container Registry.

## Notes

Tasks are stored in a local SQLite file, so data resets when a new container starts. This is a learning project.