
import os
import unittest
from dataclasses import FrozenInstanceError
from unittest.mock import patch

from opensecai.core.config import (
    settings,
    load_settings,
    get_bool,
    get_port,
)


class TestConfig(unittest.TestCase):

    def test_default_settings(self):
        with patch.dict(os.environ, {}, clear=True):
            result = load_settings(env_file="/nonexistent/.env")

        self.assertEqual(result.APP_NAME, "OpenSecAI")
        self.assertEqual(result.APP_VERSION, "0.1.0")
        self.assertEqual(result.ENVIRONMENT, "development")
        self.assertEqual(result.API_HOST, "127.0.0.1")
        self.assertEqual(result.API_PORT, 8000)
        self.assertTrue(result.DEBUG)

    def test_custom_environment_settings(self):
        custom_env = {
            "APP_NAME": "OpenSecAI-Test",
            "APP_VERSION": "0.1.0",
            "ENVIRONMENT": "testing",
            "API_HOST": "127.0.0.1",
            "API_PORT": "9000",
            "DEBUG": "false",
        }

        with patch.dict(os.environ, custom_env, clear=True):
            result = load_settings(env_file="/nonexistent/.env")

        self.assertEqual(result.APP_NAME, "OpenSecAI-Test")
        self.assertEqual(result.ENVIRONMENT, "testing")
        self.assertEqual(result.API_PORT, 9000)
        self.assertFalse(result.DEBUG)

    def test_valid_boolean_values(self):
        self.assertTrue(get_bool("true"))
        self.assertTrue(get_bool("yes"))
        self.assertTrue(get_bool("1"))
        self.assertFalse(get_bool("false"))
        self.assertFalse(get_bool("no"))
        self.assertFalse(get_bool("0"))

    def test_invalid_boolean_value(self):
        with self.assertRaises(ValueError):
            get_bool("maybe")

    def test_valid_port(self):
        self.assertEqual(get_port("8000"), 8000)
        self.assertEqual(get_port("443"), 443)
        self.assertEqual(get_port("1"), 1)
        self.assertEqual(get_port("65535"), 65535)

    def test_invalid_port_type(self):
        with self.assertRaises(ValueError):
            get_port("hello")

    def test_invalid_port_range(self):
        with self.assertRaises(ValueError):
            get_port("0")

        with self.assertRaises(ValueError):
            get_port("65536")

    def test_settings_are_immutable(self):
        with self.assertRaises(FrozenInstanceError):
            settings.APP_NAME = "Changed"


if __name__ == "__main__":
    unittest.main()

