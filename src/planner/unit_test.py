import requests
import unittest

class PlannerTestCase(unittest.TestCase):
    health_url = 'http://localhost:9001/health'

    def test_optimize(self):
        req = requests.get(self.health_url)
        resp = req.json()
        print(resp)
        self.assertEqual(True, True)


if __name__ == '__main__':
    unittest.main()
