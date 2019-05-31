import json
import unittest

from zephyrus import Zephyrus, Location, Resource, Component, \
    MinimizationFunction


class TestZephyrus(unittest.TestCase):

    def setUp(self):
        location_cl1 = Location(name='LOC_CL1', number=1,
                                resources=[Resource('LT', 5000),
                                           Resource('DDTR', 100)],
                                cost=0)
        location_cl2 = Location(name='LOC_CL2', number=1,
                                resources=[Resource('LT', 100),
                                           Resource('DDTR', 100)],
                                cost=0)
        cost = MinimizationFunction(MinimizationFunction.TOTAL_COST)
        sum_components = MinimizationFunction(
            MinimizationFunction.SUM_COMPONENTS)
        component_cl1 = Component(name='CL1', resources=[Resource('LT', 5000),
                                                         Resource('DDTR', 100)])
        component_cl2 = Component(name='CL2', resources=[Resource('LT', 5000),
                                                         Resource('DDTR', 100)])
        self.zephyrus = Zephyrus(locations=[location_cl1, location_cl2],
                                 specification=[cost, sum_components],
                                 components=[component_cl1, component_cl2])

    def test_to_json(self):
        with open('../test/test.json', 'w') as outfile:
            json.dump(json.loads(self.zephyrus.to_json_string()), outfile)

    def test_from_dict(self):
        self.test_to_json()
        with open('../test/test.json', 'r') as infile:
            self.zephyrus.from_dict(json.loads(infile.read()))


if __name__ == '__main__':
    unittest.main()
