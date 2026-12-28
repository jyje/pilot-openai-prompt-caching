import unittest
from unittest.mock import Mock

from case01_ownership import main


class CacheTest(unittest.TestCase):
    def test_prefix(self):
        self.assertTrue(main.prompt(1).startswith(main.PREFIX))
        self.assertNotEqual(main.prompt(0), main.prompt(1))

    def test_token_share(self):
        client = Mock()
        response = client.responses.create.return_value
        response.usage.input_tokens = 2048
        response.usage.input_tokens_details.cached_tokens = 1024
        self.assertEqual(main.benchmark(client, "test"), 0.5)
        self.assertEqual(client.responses.create.call_count, 3)
