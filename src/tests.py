import json
import unittest

from zephyrus import Zephyrus, Location, Resource, Component, \
    MinimizationFunction, Port, Provide, Require, Option, BindPreference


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
        component_cl1 = Component(
            name='CL1',
            resources=[Resource('LT', 5000), Resource('DDTR', 100)],
            provides=[
                Provide(ports=[Port('cl1_a'), Port('cl1_b')]),
                Provide(ports=[Port('cl1_c'), Port('cl1_d')]),
            ],
            requires=[Require(name='storage', value=1),
                      Require(name='controller', value=1)],
            conflicts=['cl2', 'cl3']
        )
        component_cl2 = Component(
            name='CL2',
            resources=[Resource('LT', 100), Resource('DDTR', 100)],
            provides=[
                Provide(ports=[Port('cl2_a'), Port('cl2_b')]),
                Provide(ports=[Port('cl2_c'), Port('cl2_d')]),
            ],
            requires=[Require(name='storage', value=1),
                      Require(name='controller', value=1)],
            conflicts=['cl1', 'cl3']
        )
        self.zephyrus = Zephyrus(locations=[location_cl1, location_cl2],
                                 specification=[
                                     MinimizationFunction(
                                         '(Controller=1 and Collector=1)'),
                                     MinimizationFunction(
                                         MinimizationFunction.TOTAL_COST),
                                     MinimizationFunction(
                                         MinimizationFunction.SUM_COMPONENTS)
                                 ],
                                 components=[component_cl1, component_cl2],
                                 options=[
                                     Option(Option.NO_SIMMETRY_BREAKING),
                                     Option(Option.RUN_ONLY_ZEPHYRUS),
                                     Option(Option.SOLVER_LEX_GECODE)
                                 ],
                                 bind_preferences=[
                                     BindPreference(BindPreference.LOCAL)
                                 ]
                                 )

    def test_to_json(self):
        with open('../test/test.json', 'w') as outfile:
            json.dump(json.loads(self.zephyrus.to_json_string()), outfile)

    def test_from_dict(self):
        self.test_to_json()
        with open('../test/test.json', 'r') as infile:
            self.zephyrus.from_dict(json.loads(infile.read()))


if __name__ == '__main__':
    unittest.main()
