from opensecai.models.base import BaseAIProvider
from opensecai.models.openai_provider import OpenAIProvider
from opensecai.models.anthropic_provider import AnthropicProvider


class ProviderRegistry:
    """Manage available AI providers."""

    def __init__(self):
        self._providers: dict[str, BaseAIProvider] = {}

    def register(self, name: str, provider: BaseAIProvider) -> None:
        """Register an AI provider."""
        self._providers[name.lower()] = provider

    def get(self, name: str) -> BaseAIProvider:
        """Retrieve a registered AI provider."""
        provider = self._providers.get(name.lower())

        if provider is None:
            raise ValueError(f"Unknown AI provider: {name}")

        return provider


def create_default_registry() -> ProviderRegistry:
    """Create a registry with the default providers."""
    registry = ProviderRegistry()

    registry.register("openai", OpenAIProvider())
    registry.register("anthropic", AnthropicProvider())

    return registry
