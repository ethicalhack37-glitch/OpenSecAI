from opensecai.models.base import BaseAIProvider


class OpenAIProvider(BaseAIProvider):
    """OpenAI model provider."""

    def generate(self, prompt: str) -> str:
        """Generate a response using an OpenAI model."""
        raise NotImplementedError(
            "OpenAI API integration is not implemented yet."
        )
