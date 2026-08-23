from fastapi import FastAPI, HTTPException
from .config import PLATFORM_CONFIG
from .models import (
    FeatureFlag,
    FeatureFlagEvaluation,
    FeatureFlagEvaluationResult,
    PlatformConfig,
)
from .store import FeatureFlagStore

app = FastAPI(
    title="AI Configuration & Feature Flag Service",
    version="1.0.0",
    description="Portfolio service for AI platform configuration and rollout controls.",
)

store = FeatureFlagStore()
store.reset()

@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "feature_flag_count": len(store.flags),
        "environment": PLATFORM_CONFIG.environment,
    }

@app.get("/v1/config", response_model=PlatformConfig)
def get_config() -> PlatformConfig:
    return PLATFORM_CONFIG

@app.get("/v1/flags")
def list_flags() -> dict:
    return {"flags": store.list_flags()}

@app.post("/v1/flags", response_model=FeatureFlag)
def upsert_flag(flag: FeatureFlag) -> FeatureFlag:
    return store.upsert(flag)

@app.post(
    "/v1/flags/evaluate",
    response_model=FeatureFlagEvaluationResult,
)
def evaluate_flag(
    payload: FeatureFlagEvaluation,
) -> FeatureFlagEvaluationResult:
    if store.get(payload.name) is None:
        raise HTTPException(status_code=404, detail="Feature flag not found")

    return FeatureFlagEvaluationResult(
        name=payload.name,
        subject_id=payload.subject_id,
        enabled=store.evaluate(payload.name, payload.subject_id),
    )
