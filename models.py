from pydantic import BaseModel, Field

class FeatureFlag(BaseModel):
    name: str = Field(min_length=1)
    enabled: bool = False
    rollout_percentage: int = Field(default=0, ge=0, le=100)
    description: str = ""

class FeatureFlagEvaluation(BaseModel):
    name: str = Field(min_length=1)
    subject_id: str = Field(min_length=1)

class FeatureFlagEvaluationResult(BaseModel):
    name: str
    subject_id: str
    enabled: bool

class PlatformConfig(BaseModel):
    environment: str
    default_model: str
    fallback_model: str
    max_latency_ms: int
    quality_gate_enabled: bool
