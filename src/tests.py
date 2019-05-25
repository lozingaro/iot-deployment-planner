import json
import unittest

from zephyrus import Zephyrus, Location, Resource, Component, Require, Provide


class TestZephyrus(unittest.TestCase):

    def setUp(self):
        require = Require(name="cl1", value=1)
        provide = Provide()
        component = Component("Controller")
        component.add_require(require=require)
        component.add_provide(provide=provide)
        location = Location(name='LOC_CDC1', cost=1000)
        resource = Resource(name='Core', value=4)
        location.add_resource(resource)
        self.zephyrus = Zephyrus()
        self.zephyrus.add_bind_preference("local")
        self.zephyrus.add_option("--run-only-zephyrus")
        self.zephyrus.add_location(location=location)

    def test_to_json(self):
        j = self.zephyrus.to_json()
        json.loads(j)


if __name__ == '__main__':
    unittest.main()
