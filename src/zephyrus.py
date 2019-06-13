from __future__ import annotations

from typing import List, Union

from foehn import Port, Value, ConsumableResource, ProvideNonConsumableResource, \
    RequireNonConsumableResource


class Require(object):
    __port: Port
    __number: int

    def __init__(self, port: Port, number: int = -1):
        """
        Provide (multi)ports
        :param port: provide port component
        :param number: Number associated to a provide port (-1 for infinite)
        """
        self.__port = port
        self.__number = number

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__port.get_name() == other.get_port().get_name()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__port.get_name() != other.get_port().get_name()

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\":%d' % (
            self.__port.get_name(),
            self.__number
        )

    def get_port(self):
        """

        :return:
        """
        return self.__port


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

    def add_port(self, port: Port) -> Provide:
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
            ','.join([f'\"{p.get_name()}\"' for p in self.__ports])
        )


class Conflict(object):
    __port: Port

    def __init__(self, port: Port):
        """

        :param port:
        """
        self.__port = port

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__port.get_name() == other.get_port().get_name()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__port.get_name() != other.get_port().get_name()

    def to_json_string(self):
        """

        :return:
        """
        return '\"%s\"' % self.__port.get_name()

    def get_port(self):
        """

        :return:
        """
        return self.__port


class Location(object):
    __name: str
    __number: int
    __resources: List[Union[ConsumableResource, ProvideNonConsumableResource]]
    __cost: int

    def __init__(self, name: str, number: int = 1,
                 resources: List[
                     Union[
                         ConsumableResource, ProvideNonConsumableResource]] = None,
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

    def add_resource(self, resource: Union[ConsumableResource,
                                           ProvideNonConsumableResource]) -> object:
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


class Component(object):
    __name: str
    __resources: List[Union[ConsumableResource, RequireNonConsumableResource]]
    __provides: List[Provide]
    __requires: List[Require]
    __conflicts: List[Conflict]

    def __init__(self, name: str, resources: List[Union[
        ConsumableResource,
        RequireNonConsumableResource]], provides: List[Provide] = None,
                 requires: List[Require] = None,
                 conflicts: List[Conflict] = None):
        """

        :param name: The label for this component
        :param resources: Resources consumed by the component
        """
        self.__name = name
        self.__resources = resources
        if provides is None:
            provides = []
        self.__provides = provides
        if requires is None:
            requires = []
        self.__requires = requires
        if conflicts is None:
            conflicts = []
        self.__conflicts = conflicts

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__name == other.get_name()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__name != other.get_name()

    def add_provide(self, provide: Provide) -> Component:
        """
        Add a provide to this component
        :param provide: The provide object
        :return: The component itself
        """
        self.__provides.append(provide)
        return self

    def add_require(self, require: Require) -> Component:
        """
        Add a requirement to this component
        :param require: The require object
        :return: The component itself
        """
        if require not in self.__requires:
            self.__requires.append(require)
        return self

    def add_conflict(self, conflict: Conflict) -> Component:
        """
        Add a conflict to this component
        :param conflict: The conflict label
        :return: The component itself
        """
        if conflict not in self.__conflicts:
            self.__conflicts.append(conflict)
        return self

    def add_resource(self, resource: Union[ConsumableResource,
                                           RequireNonConsumableResource]
                     ) -> Component:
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
                   ','.join([c.to_json_string() for c in self.__conflicts]),
                   ','.join([res.to_json_string() for res in
                             self.__resources])
               )

    def get_name(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__name


class Option(Value):
    RUN_ONLY_ZEPHYRUS: str = '--run-only-zephyrus'
    NO_SIMMETRY_BREAKING: str = '--no-simmetry-breaking'
    SOLVER_LEX_GECODE: str = '--solver lex-gecode'


class BindPreference(Value):
    LOCAL: str = 'local'


class MinimizationFunction(Value):
    TOTAL_COST = 'cost'
    SUM_COMPONENTS = '(sum ?y in components: ?y)'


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

    def add_bind_preference(self,
                            bind_preference: BindPreference) -> Zephyrus:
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
                    # zephyrus input contains only consumable resources
                    ConsumableResource(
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
                        # zephyrus input contains only consumable resources
                        ConsumableResource(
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
                    requires=[Require(port=Port(name=req),
                                      number=d['components'][name]['requires'][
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
