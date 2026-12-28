import unittest

from opensecai.models.registry import create_default_registry
from opensecai.models.openai_provider import OpenAIProvider
from opensecai.models.anthropic_provider import AnthropicProvider


class TestProviderRegistry(unittest.TestCase):

    def setUp(self):
        self.registry = create_default_registry()

    def test_openai_provider(self):
        provider = self.registry.get("openai")
        self.assertIsInstance(provider, OpenAIProvider)

    def test_anthropic_provider(self):
        provider = self.registry.get("anthropic")
        self.assertIsInstance(provider, AnthropicProvider)

    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            self.registry.get("unknown")


if __name__ == "__main__":
    unittest.main()
