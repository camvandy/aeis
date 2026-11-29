import unittest

from policy import select_value


class SelectValueTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(select_value({}, "limit", 30), 30)

    def test_none(self):
        self.assertEqual(select_value({"limit": None}, "limit", 30), 30)

    def test_zero(self):
        self.assertEqual(select_value({"limit": 0}, "limit", 30), 0)

    def test_false(self):
        self.assertIs(select_value({"enabled": False}, "enabled", True), False)

    def test_empty(self):
        self.assertEqual(select_value({"label": ""}, "label", "auto"), "")

    def test_present(self):
        self.assertEqual(select_value({"limit": 12}, "limit", 30), 12)
