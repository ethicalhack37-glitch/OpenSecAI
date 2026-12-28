import unittest
from dataclasses import FrozenInstanceError

from opensecai.models.model_config import ModelConfig


class TestModelConfig(unittest.TestCase):

    def test_valid_openai_config(self):
        config = ModelConfig(
            provider="openai",
            model_name="gpt-4o",
        )

        self.assertEqual(config.provider, "openai")
        self.assertEqual(config.model_name, "gpt-4o")
        self.assertTrue(config.enabled)

    def test_valid_anthropic_config(self):
        config = ModelConfig(
            provider="anthropic",
            model_name="claude-sonnet",
        )

        self.assertEqual(config.provider, "anthropic")

    def test_unsupported_provider(self):
        with self.assertRaises(ValueError):
            ModelConfig(
                provider="google",
                model_name="gemini",
            )

    def test_empty_model_name(self):
        with self.assertRaises(ValueError):
            ModelConfig(
                provider="openai",
                model_name="   ",
            )

    def test_config_is_immutable(self):
        config = ModelConfig(
            provider="openai",
            model_name="gpt-4o",
        )

        with self.assertRaises(FrozenInstanceError):
            config.model_name = "gpt-5"


if __name__ == "__main__":
    unittest.main()
