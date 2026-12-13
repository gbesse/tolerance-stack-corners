import unittest
from tolerance_stack_corners import run

class DecemberRegression(unittest.TestCase):
    def test_exact_limit_is_inclusive_and_negative_margin_identifies_failure(self):
        terms = [{"id":"a","coefficient":-2,"nominal":3,"half_width":1}]
        result = run({"terms":terms,"acceptance_limits":{"minimum":-8,"maximum":-4}})
        self.assertEqual(result["acceptance"],{"within_limits":True,"minimum_margin":0,"maximum_margin":0})
        result = run({"terms":terms,"acceptance_limits":{"minimum":-7,"maximum":-3}})
        self.assertEqual(result["acceptance"]["minimum_margin"],-1)
        self.assertFalse(result["acceptance"]["within_limits"])
