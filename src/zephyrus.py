from typing import List


class Resource(object):
    name: str
    value: int

    def __init__(self, name: str = '', value: int = 0):
        self.name = name
        self.value = value

    def to_json(self) -> str:
        return '\"%s\":%s' % (
            self.name,
            self.value
        )


class Location(object):
    name: str
    num: int
    resources: List[Resource]
    cost: int

    def __init__(self, name: str = '', num: int = 1, cost: int = 0):
        self.name = name
        self.num = num
        self.resources = []
        self.cost = cost

    def add_resource(self, resource: Resource):
        if resource not in self.resources:
            self.resources.append(resource)

    def to_json(self) -> str:
        return '\"%s\":{\"cost\":%d,\"num\":%d,\"resources\":{%s}}' % (
            self.name,
            self.cost,
            self.num,
            ','.join([r.to_json() for r in self.resources])
        )


class Require(object):
    name: str
    value: int

    def __init__(self, name: str = '', value: int = 0):
        self.name = name
        self.value = value

    def to_json(self) -> str:
        return '\"%s\":%s' % (
            self.name,
            self.value
        )


class Provide(object):
    num: int
    ports: List[str]

    def __init__(self, num: int = 1):
        self.num = num
        self.ports = []

    def add_port(self, port):
        if port not in self.ports:
            self.ports.append(port)

    def to_json(self) -> str:
        return '\"num\":%d,\"ports\":[%s]' % (
            self.num,
            ','.join(['\"%s\"' % p for p in self.ports])
        )


class Component(object):
    name: str
    provides: List[Provide]
    requires: List[Require]
    conflicts: List[str]
    resources: List[Resource]

    def __init__(self, name: str = ''):
        self.name = name
        self.provides = []
        self.requires = []
        self.conflicts = []
        self.resources = []

    def add_provide(self, provide: Provide):
        if provide not in self.provides:
            self.provides.append(provide)

    def add_require(self, require: Require):
        if require not in self.requires:
            self.requires.append(require)

    def add_conflict(self, conflict: str):
        if conflict not in self.conflicts:
            self.conflicts.append(conflict)

    def add_resource(self, resource: Resource):
        if resource not in self.resources:
            self.resources.append(resource)

    def to_json(self) -> str:
        return '\"%s\":{' \
               '\"provides\":[%s],' \
               '\"requires\":{%s},' \
               '\"conflicts\":[%s],' \
               '\"resources\":{%s}}' % (
                   self.name,
                   ','.join([p.to_json() for p in self.provides]),
                   ','.join([req.to_json() for req in self.requires]),
                   ','.join(['\"%s\"' % c for c in self.conflicts]),
                   ','.join([res.to_json() for res in self.resources])
               )


class Zephyrus(object):
    components: List[Component]
    locations: List[Location]
    specification: str
    options: List[str]
    bind_preferences: List[str]

    def __init__(self, specification: str = 'cost; (sum ?y in components: ?y)'):
        self.components = []
        self.locations = []
        self.specification = specification
        self.options = []
        self.bind_preferences = []

    def add_component(self, component: Component):
        if component not in self.components:
            self.components.append(component)

    def add_location(self, location: Location):
        if location not in self.locations:
            self.locations.append(location)

    def add_bind_preference(self, bind_preference: str):
        if bind_preference not in self.bind_preferences:
            self.bind_preferences.append(bind_preference)

    def add_option(self, option: str):
        if option not in self.options:
            self.options.append(option)

    def to_json(self) -> str:
        return '{' \
               '\"components\":{%s},' \
               '\"locations\":{%s},' \
               '\"specification\":\"%s\",' \
               '\"options\":[%s],' \
               '\"bind preferences\":[%s]' \
               '}' % (
                   ','.join([c.to_json() for c in self.components]),
                   ','.join([l.to_json() for l in self.locations]),
                   self.specification,
                   ','.join(['\"%s\"' % o for o in self.options]),
                   ','.join(['\"%s\"' % b for b in self.bind_preferences])
               )
