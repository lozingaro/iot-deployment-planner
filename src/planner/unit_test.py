import requests
import unittest


class PlannerTestCase(unittest.TestCase):
    health_url = 'http://localhost:9001/health'

    def test_optimize(self):
        req = requests.get(self.health_url)
        resp = req.text
        ok = 'OK\n'
        self.assertEqual(resp, ok)


if __name__ == '__main__':
    unittest.main()
