from __future__ import annotations

from typing import List


class Resource(object):
    __name: str
    __value: int

    def __init__(self, name: str, value: int):
        """
        The object representation of a resource
        :param name: The label for this object
        :param value: The value of this peculiar resource
        """
        self.__name = name
        self.__value = value

    def __eq__(self, other):
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__name == other.get_name()
        return False

    def __ne__(self, other):
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__name != other.get_name()

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\":%s' % (
            self.__name,
            self.__value
        )

    def get_name(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__name


class Location(object):
    __name: str
    __number: int
    __resources: List[Resource]
    __cost: int  # TODO where do I put the converter to float?

    def __init__(self, name: str, number: int = 1,
                 resources: List[Resource] = None,
                 cost: int = 0):
        """
        The Location object representasion
        :param name: The label for this location
        :param number: Number of locations of this type
        :param resources: Resources provided by this location type
        :param cost: Cost of a single element of this location type
        """
        self.__name = name
        self.__number = number
        if resources is None:
            resources = []
        self.__resources = resources
        self.__cost = cost

    def __eq__(self, other):
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__name == other.get_name()
        return False

    def __ne__(self, other):
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__name != other.get_name()

    def add_resource(self, resource: Resource) -> object:
        """
        Add a resource to this location if not present
        :param resource:
        :return: the location itself
        """
        if resource not in self.__resources:
            self.__resources.append(resource)
        return self

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\":{\"cost\":%d,\"num\":%d,\"resources\":{%s}}' % (
            self.__name,
            self.__cost,
            self.__number,
            ','.join([r.to_json_string() for r in self.__resources])
        )

    def get_name(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__name


class Require(object):
    __name: str
    __value: int

    def __init__(self, name: str, value: int = -1):
        """
        Require port (a -1 is used by the bind optimizer to add optional
        bindings)
        :param name: the label for this requirement
        :param value: -1 indicates an optional value for the requirement
        """
        self.__name = name
        self.__value = value

    def __eq__(self, other):
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__name == other.get_name()
        return False

    def __ne__(self, other):
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__name != other.get_name()

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\":%s' % (
            self.__name,
            self.__value
        )

    def get_name(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__name


class Port(object):
    __name: str

    def __init__(self, name: str):
        self.__name = name

    def __eq__(self, other):
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__name == other.get_name()
        return False

    def __ne__(self, other):
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__name != other.get_name()

    def get_name(self) -> str:
        return self.__name


class Provide(object):
    __number: int
    __ports: List[Port]

    def __init__(self, ports: List[Port], num: int = -1):
        """
        Provide (multi)ports
        :param ports: List of provide components
        :param num: Number associated to a provide port (-1 for infinite)
        """
        self.__number = num
        self.__ports = ports

    def add_port(self, port: Port) -> object:
        """
        Add a port to this provide object
        :param port: The port to be added
        :return: The provide instance with new port
        """
        if port not in self.__ports:
            self.__ports.append(port)
        return self

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{\"num\":%d,\"ports\":[%s]}' % (
            self.__number,
            ','.join(['\"%s\"' % p.get_name() for p in self.__ports])
        )


class Component(object):
    __name: str
    __provides: List[Provide]
    __requires: List[Require]
    __conflicts: List[str]
    __resources: List[Resource]

    def __init__(self, name: str, resources: List[Resource],
                 provides: List[Provide] = None, requires: List[Require] = None,
                 conflicts: List[str] = None):
        """

        :param name: The label for this component
        :param resources: Resources consumed by the component
        """
        self.__name = name
        if provides is None:
            provides = []
        self.__provides = provides
        if requires is None:
            requires = []
        self.__requires = requires
        if conflicts is None:
            conflicts = []
        self.__conflicts = conflicts
        self.__resources = resources

    def __eq__(self, other):
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__name == other.get_name()
        return False

    def __ne__(self, other):
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__name != other.get_name()

    def add_provide(self, provide: Provide) -> object:
        """
        Add a provide to this component
        :param provide: The provide object
        :return: The component itself
        """
        self.__provides.append(provide)
        return self

    def add_require(self, require: Require) -> object:
        """
        Add a requirement to this component
        :param require: The require object
        :return: The component itself
        """
        if require not in self.__requires:
            self.__requires.append(require)
        return self

    def add_conflict(self, conflict: str) -> object:
        """
        Add a conflict to this component
        :param conflict: The conflict label
        :return: The component itself
        """
        if conflict not in self.__conflicts:
            self.__conflicts.append(conflict)
        return self

    def add_resource(self, resource: Resource) -> object:
        """

        :param resource:
        :return:
        """
        if resource not in self.__resources:
            self.__resources.append(resource)
        return self

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\":{' \
               '\"provides\":[%s],' \
               '\"requires\":{%s},' \
               '\"conflicts\":[%s],' \
               '\"resources\":{%s}' \
               '}' % (
                   self.__name,
                   ','.join([p.to_json_string() for p in self.__provides]),
                   ','.join([req.to_json_string() for req in self.__requires]),
                   ','.join(['\"%s\"' % c for c in self.__conflicts]),
                   ','.join([res.to_json_string() for res in self.__resources])
               )

    def get_name(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__name


class Option(object):
    __value: str

    RUN_ONLY_ZEPHYRUS: str = '--run-only-zephyrus'
    NO_SIMMETRY_BREAKING: str = '--no-simmetry-breaking'
    SOLVER_LEX_GECODE: str = '--solver lex-gecode'

    def __init__(self, value: str):
        """

        :param value: The value for this option
        """
        self.__value = value

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__value == other.get_value()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__value != other.get_value()

    def get_value(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__value


class BindPreference(object):
    __value: str

    LOCAL: str = 'local'

    def __init__(self, value: str):
        """

        :param value: The preference in string format
        """
        self.__value = value

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__value == other.get_value()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__value != other.get_value()

    def get_value(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__value


class MinimizationFunction(object):
    __value: str

    TOTAL_COST = 'cost'  # TODO should this become a method returning the instance of the object with value 'cost'?
    SUM_COMPONENTS = '(sum ?y in components: ?y)'  # TODO the same applies for this one

    def __init__(self, value: str):
        self.__value = value

    def get_value(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__value


class Zephyrus(object):
    __components: List[Component]
    __locations: List[Location]
    __specification: List[MinimizationFunction]
    __options: List[Option]
    __bind_preferences: List[BindPreference]

    def __init__(self, locations: List[Location],
                 specification: List[MinimizationFunction],
                 components: List[Component], options: List[Option] = None,
                 bind_preferences: List[BindPreference] = None):
        """
        The Zephyrus object rapresentation
        :param locations: List of the locations
        :param specification: Declarative specification, list of the functions
        to be minimized by the optimizer
        :param components: List of the possible components
        :param options: Optional options to pass to the script run.py that runs
        zephyrus and the binding optimizer
        :param bind_preferences: Declarative specification of the preferences
        """
        self.__components = components
        self.__locations = locations
        self.__specification = specification
        if options is None:
            options = []
        self.__options = options
        if bind_preferences is None:
            bind_preferences = []
        self.__bind_preferences = bind_preferences

    def add_component(self, component: Component) -> Zephyrus:
        """
        Add a new component to this Zephyrus instance
        :param component: The component to be added
        :return: The Zephyrus instance with the new component
        """
        if component not in self.__components:
            self.__components.append(component)
        return self

    def add_location(self, location: Location) -> Zephyrus:
        """
        Add a new location to this Zephyrus instance
        :param location: The location to be added
        :return: The Zephyrus instance with the new location
        """
        if location not in self.__locations:
            self.__locations.append(location)
        return self

    def add_bind_preference(self, bind_preference: BindPreference) -> Zephyrus:
        """
        Add a new bind preference to this Zephyrus instance
        :param bind_preference: The bind preference to be added
        :return: The Zephyrus instance with the new bound preference
        """
        if bind_preference not in self.__bind_preferences:
            self.__bind_preferences.append(bind_preference)
        return self

    def add_option(self, option: Option) -> Zephyrus:
        """
        Add a new option to this Zephyrus instace
        :param option: The option to be added
        :return: The Zephyrus instance with the new option
        """
        if option not in self.__options:
            self.__options.append(option)
        return self

    def add_function(self, function: MinimizationFunction) -> object:
        """
        Add a new function to minimize
        :param function: The function to be minimized
        :return: The Zephyrus instace with the new function
        """
        if function not in self.__specification:
            self.__specification.append(function)
        return self

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"components\":{%s},' \
               '\"locations\":{%s},' \
               '\"specification\":\"%s\",' \
               '\"options\":[%s],' \
               '\"bind preferences\":[%s]' \
               '}' % (
                   ','.join([c.to_json_string() for c in self.__components]),
                   ','.join([l.to_json_string() for l in self.__locations]),
                   ';'.join(
                       [spec.get_value() for spec in self.__specification]),
                   ','.join(
                       ['\"%s\"' % o.get_value() for o in self.__options]),
                   ','.join(['\"%s\"' % b.get_value() for b in
                             self.__bind_preferences])
               )

    @staticmethod
    def from_dict(d: dict) -> Zephyrus:
        """
        Compose a new instance of a zephyrus starting from a dict, it sould be
        tipically used in combinatin with json formatted file reading
        :param d: the dictionary (e.g. using json.loads(filepath)
        :return: a new Zephyrus instanced object
        """
        return Zephyrus(
            locations=[Location(
                name=name,
                number=d['locations'][name]['num'],
                resources=[
                    Resource(
                        res,
                        d['locations'][name]['resources'][res]
                    ) for res in d['locations'][name]['resources']
                ],
                cost=d['locations'][name]['cost']
            ) for name in d['locations']],
            specification=[MinimizationFunction(f) for f in
                           d['specification'].split(';')],
            components=[
                Component(
                    name=str(name),
                    resources=[
                        Resource(
                            res,
                            d['components'][name]['resources'][res]
                        ) for res in d['components'][name]['resources']
                    ],
                    provides=[
                        Provide(
                            ports=[
                                Port(name=str(i))
                                for i in
                                d['components'][name]['provides'][p]['ports']
                            ],
                            num=d['components'][name]['provides'][p]['num']
                        ) for p in range(len(d['components'][name]['provides']))
                    ] if 'provides' in d['components'][name] else [],
                    requires=[Require(name=req,
                                      value=d['components'][name]['requires'][
                                          req]) for req in
                              d['components'][name][
                                  'requires']] if 'requires' in d['components'][
                        name] else [],
                    conflicts=[str(i) for i in d['components'][name][
                        'conflicts']] if 'conflicts' in d['components'][
                        name] else []
                ) for name in d['components']
            ],
            options=[Option(str(o)) for o in
                     d['options']] if 'options' in d else [],
            bind_preferences=[BindPreference(str(b)) for b in d[
                'bind preferences']] if 'bind preference' in d else []
        )
