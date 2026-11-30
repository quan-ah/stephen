import unittest

from check import check_site


class CheckSiteTest(unittest.TestCase):
    def test_unreachable_site_is_down(self):
        self.assertFalse(check_site("http://127.0.0.1:9", 1))


if __name__ == "__main__":
    unittest.main()
