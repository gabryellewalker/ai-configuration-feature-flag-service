# AI Configuration & Feature Flag Service

A runnable FastAPI portfolio project that simulates configuration and feature-flag management for AI platform services.

## What It Demonstrates
- FastAPI backend development
- AI platform/tooling concepts
- Environment-based configuration
- Feature flags
- Safe defaults
- Gradual rollout controls
- Request validation
- Health and configuration endpoints
- Automated API tests
- Modular Python architecture

## Use Case
AI foundation teams often need a safe way to control model features, experiments, routing behavior, evaluation gates, and rollout settings without changing application code for every update.

This project provides a simple in-memory configuration service that supports:
- Feature enable/disable controls
- Percentage rollouts
- Environment-specific settings
- Model-routing configuration
- Quality-gate configuration
- Safe fallback defaults

## Endpoints
- `GET /health`
- `GET /v1/config`
- `GET /v1/flags`
- `POST /v1/flags`
- `POST /v1/flags/evaluate`

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Interactive docs: `/docs`

## Run Tests
```bash
pytest
```

## Portfolio Note
This project uses synthetic configuration data and an in-memory store. It demonstrates platform patterns rather than production infrastructure.
