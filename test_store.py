from app.models import FeatureFlag
from app.store import FeatureFlagStore

def test_disabled_flag_returns_false():
    store = FeatureFlagStore()
    store.upsert(
        FeatureFlag(
            name="test",
            enabled=False,
            rollout_percentage=100,
        )
    )
    assert store.evaluate("test", "user-1") is False

def test_full_rollout_returns_true():
    store = FeatureFlagStore()
    store.upsert(
        FeatureFlag(
            name="test",
            enabled=True,
            rollout_percentage=100,
        )
    )
    assert store.evaluate("test", "user-1") is True

def test_rollout_is_deterministic():
    store = FeatureFlagStore()
    store.upsert(
        FeatureFlag(
            name="test",
            enabled=True,
            rollout_percentage=50,
        )
    )
    first = store.evaluate("test", "user-123")
    second = store.evaluate("test", "user-123")
    assert first == second
