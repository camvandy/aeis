import unittest

from producer import encode_delay
from consumer import decode_delay


class DelayContractTests(unittest.TestCase):
    def test_wire_units(self):
        self.assertEqual(encode_delay(2), {"delay_ms": 2000})

    def test_zero_round_trip(self):
        self.assertEqual(decode_delay(encode_delay(0)), 0)

    def test_nonzero_round_trip(self):
        self.assertEqual(decode_delay(encode_delay(3)), 3)
