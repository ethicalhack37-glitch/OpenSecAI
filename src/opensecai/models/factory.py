from opensecai.models.model_config import ModelConfig
from opensecai.models.registry import (
    ProviderRegistry,
    create_default_registry,
)


class AIProviderFactory:
    """Create AI providers using model configuration."""

    def __init__(self, registry: ProviderRegistry | None = None):
        self.registry = registry or create_default_registry()

    def create(self, config: ModelConfig):
        """Create the configured AI provider."""

        if not config.enabled:
            raise ValueError("AI provider is disabled.")

        return self.registry.get(config.provider)
