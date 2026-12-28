from dataclasses import dataclass


SUPPORTED_PROVIDERS = {"openai", "anthropic"}


@dataclass(frozen=True)
class ModelConfig:
    """Configuration for an AI model."""

    provider: str
    model_name: str
    enabled: bool = True

    def __post_init__(self):
        if self.provider not in SUPPORTED_PROVIDERS:
            raise ValueError(
                f"Unsupported AI provider: {self.provider}"
            )

        if not self.model_name.strip():
            raise ValueError("Model name cannot be empty.")
