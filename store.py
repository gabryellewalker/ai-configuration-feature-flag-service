import hashlib
from .models import FeatureFlag

class FeatureFlagStore:
    def __init__(self) -> None:
        self.flags: dict[str, FeatureFlag] = {}

    def reset(self) -> None:
        self.flags = {
            "prompt_regression_gate": FeatureFlag(
                name="prompt_regression_gate",
                enabled=True,
                rollout_percentage=100,
                description="Run prompt regression checks before rollout.",
            ),
            "new_model_router": FeatureFlag(
                name="new_model_router",
                enabled=True,
                rollout_percentage=25,
                description="Gradual rollout for a new model-routing strategy.",
            ),
            "experimental_rag_retriever": FeatureFlag(
                name="experimental_rag_retriever",
                enabled=False,
                rollout_percentage=0,
                description="Experimental retrieval path.",
            ),
        }

    def upsert(self, flag: FeatureFlag) -> FeatureFlag:
        self.flags[flag.name] = flag
        return flag

    def list_flags(self) -> list[FeatureFlag]:
        return list(self.flags.values())

    def get(self, name: str) -> FeatureFlag | None:
        return self.flags.get(name)

    def evaluate(self, name: str, subject_id: str) -> bool:
        flag = self.get(name)
        if flag is None or not flag.enabled:
            return False
        if flag.rollout_percentage >= 100:
            return True
        if flag.rollout_percentage <= 0:
            return False

        digest = hashlib.sha256(
            f"{name}:{subject_id}".encode("utf-8")
        ).hexdigest()
        bucket = int(digest[:8], 16) % 100
        return bucket < flag.rollout_percentage
