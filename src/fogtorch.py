from typing import List


class Node(object):
    pass


class Link(object):
    pass


class Thing(object):
    def __init__(self, name: str = None, thing_type: str = None,
                 x: float = None,
                 y: float = None, fog_node: str = None, cost: int = None):
        self.name = name
        self.type = thing_type
        self.x = x
        self.y = y
        self.fog_node = fog_node
        self.cost = cost


class Infrastructure(object):
    def __init__(self, nodes: List[Node] = None, links: List[Link] = None,
                 things: List[Thing] = None):
        self.nodes = nodes
        self.links = links
        self.things = things


class Component(object):
    pass


class Application(object):
    def __init__(self, components: List[Component] = None,
                 links: List[Link] = None):
        self.components = components
        self.links = links


class FogTorch(object):
    def __init__(self, infrastructure: Infrastructure = None,
                 application: Application = None):
        self.infrastructure = infrastructure
        self.application = application
