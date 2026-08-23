from .models import PlatformConfig

PLATFORM_CONFIG = PlatformConfig(
    environment="portfolio",
    default_model="foundation-large",
    fallback_model="foundation-small",
    max_latency_ms=1500,
    quality_gate_enabled=True,
)
