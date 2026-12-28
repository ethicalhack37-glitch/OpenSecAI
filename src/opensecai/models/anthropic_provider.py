from opensecai.models.base import BaseAIProvider


class AnthropicProvider(BaseAIProvider):
    """Anthropic model provider."""

    def generate(self, prompt: str) -> str:
        """Generate a response using an Anthropic model."""
        raise NotImplementedError(
            "Anthropic API integration is not implemented yet."
        )
