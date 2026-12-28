from abc import ABC, abstractmethod


class BaseAIProvider(ABC):
    """Base interface for all AI model providers."""

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate a response from an AI model."""
        pass
