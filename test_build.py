import unittest
from build import render

class BuildTests(unittest.TestCase):
    def test_heading(self):
        self.assertEqual(render("# Test"), "<h1>Test</h1>")

    def test_bold(self):
        self.assertEqual(render("**Test**"), "<p><strong>Test</strong></p>")

    def test_empty(self):
        self.assertEqual(render(""), "")
