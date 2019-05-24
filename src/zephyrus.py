from typing import List


class Resource(object):
    def __init__(self, name: str, value: int):
        self.name = name
        self.value = value


class Location(object):
    def __init__(self, name: str, num: int, resources: List[Resource],
                 cost: int):
        self.name = name
        self.num = num
        self.resources = resources
        self.cost = cost


class Zephyrus(object):
    def __init__(self, locations: List[Location]):
        self.locations = locations
