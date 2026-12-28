import unittest

from opensecai.models.factory import AIProviderFactory
from opensecai.models.model_config import ModelConfig
from opensecai.models.openai_provider import OpenAIProvider
from opensecai.models.anthropic_provider import AnthropicProvider


class TestAIProviderFactory(unittest.TestCase):

    def setUp(self):
        self.factory = AIProviderFactory()

    def test_create_openai_provider(self):
        config = ModelConfig(
            provider="openai",
            model_name="gpt-4o",
        )

        provider = self.factory.create(config)

        self.assertIsInstance(provider, OpenAIProvider)

    def test_create_anthropic_provider(self):
        config = ModelConfig(
            provider="anthropic",
            model_name="claude-sonnet",
        )

        provider = self.factory.create(config)

        self.assertIsInstance(provider, AnthropicProvider)

    def test_disabled_provider(self):
        config = ModelConfig(
            provider="openai",
            model_name="gpt-4o",
            enabled=False,
        )

        with self.assertRaisesRegex(
            ValueError,
            "AI provider is disabled.",
        ):
            self.factory.create(config)


if __name__ == "__main__":
    unittest.main()
