import unittest
from checker import check_claims
from examples import REFERENCE, CASES

class CheckerExamplesTest(unittest.TestCase):
    def test_supported_case(self):
        result = check_claims(REFERENCE, CASES["supported"])
        self.assertEqual(result[0].verdict, "supported")

    def test_unsupported_case(self):
        result = check_claims(REFERENCE, CASES["unsupported"])
        self.assertEqual(result[0].verdict, "unsupported")

    def test_in_between_case(self):
        result = check_claims(REFERENCE, CASES["in_between"])
        self.assertEqual(result[0].verdict, "partially supported")

if __name__ == "__main__":
    unittest.main()
