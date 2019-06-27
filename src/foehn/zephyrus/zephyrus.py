from __future__ import annotations
import sys
from typing import Union, List


class Port(object):
    __name: str

    def __init__(self, name: str):
        """
        This is a functional entity, could be a requirement or a provision.
        :param name: The name associated with this port, unique identifier
        """
        self.__name = name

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

    def to_json_string(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\"' % self.__name

    def get_name(self) -> str:
        return self.__name


class ConsumableResource(object):
    _label: str
    _value: int

    def __init__(self, name: str, value: Union[str, int, float]):
        """
        A stock or supply of assets useful for a port or a location in order to
        function effectively. In its original version, only consumable resources
        are considered in this class. See NonConsumable for a non-consumable
        resource definition.
        :param name: The name associated with this resource
        :param value: A numeric representation (a quantity) of this resource
        """
        self._label = '_'.join(name.lower().split())
        if isinstance(value, str):
            if value == 'MAX_INT':
                value = sys.maxsize
            else:
                raise ValueError
        if isinstance(value, float):
            import decimal
            value = int(value * 10 ** abs(
                decimal.Decimal(str(value)).as_tuple().exponent))
        self._value = value

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self._label == other.get_label()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self._label != other.get_label()

    def get_label(self) -> str:
        return self._label

    def get_value(self):
        return self._value

    def to_json_string(self):
        """
        A JSON formatted string representation of this object
        :return:
        """
        return '\"%s\":%d' % (self._label, self._value)


class ConsumableResourceRequire(ConsumableResource):
    pass


class ConsumableResourceProvide(ConsumableResource):
    pass


class NonConsumableResourceProvide(object):
    __resources: List[ConsumableResource]

    def __init__(self, name: str, values: List[Union[str, int]],
                 number: int = 100):
        """
        A non-consumable resource, such as latency or a qualitative attribute.
        :param name: The unique identifier for this resource
        """

        self.__resources = [ConsumableResource(f'{name}_{i}', number) for i
                            in values]

    def to_json_string(self):
        """
        A JSON formatted string representation of this object
        :return:
        """
        return ','.join([r.to_json_string() for r in self.__resources])


class NonConsumableResourceRequire(object):
    _label: str
    _value: int

    def __init__(self, name: str, value: Union[str, int]):
        """

        :param name:
        :param value:
        """
        self._label = '_'.join(f'{name}_{value}'.lower().split())
        self._value = 1

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self._label == other.get_label()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self._label != other.get_label()

    def get_label(self) -> str:
        return self._label

    def get_value(self):
        return self._value

    def to_json_string(self):
        """
        A JSON formatted string representation of this object
        :return:
        """
        return '\"%s\":%d' % (self._label, self._value)


class Value(object):
    __value: str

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

    def to_json_string(self, sep = '\"') -> str:
        return f'{sep}{self.__value}{sep}'


class FunctionalRequire(object):
    __port: Port
    __number: int

    def __init__(self, port: Port, num: int = -1):
        """
        Require ports, a -1 is used by the bind optimizer to add optional
        bindings
        :param port: required port component
        :param num: Number associated to a require port
        """
        self.__port = port
        self.__number = num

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
        return '%s:%d' % (
            self.__port.to_json_string(),
            self.__number
        )

    def get_port(self):
        """

        :return:
        """
        return self.__port


class FunctionalProvide(object):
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

    def add_port(self, port: Port) -> FunctionalProvide:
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
            ','.join([p.to_json_string() for p in self.__ports])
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


class Component(object):
    __name: str
    __resources: List[
        Union[ConsumableResourceRequire, NonConsumableResourceRequire]]
    __provides: List[FunctionalProvide]
    __requires: List[FunctionalRequire]
    __conflicts: List[Conflict]

    def __init__(self, name: str, resources: List[Union[
        ConsumableResource,
        NonConsumableResourceRequire]],
                 provides: List[FunctionalProvide] = None,
                 requires: List[FunctionalRequire] = None,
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

    def add_provide(self, provide: FunctionalProvide) -> Component:
        """
        Add a provide to this component
        :param provide: The provide object
        :return: The component itself
        """
        self.__provides.append(provide)
        return self

    def add_require(self, require: FunctionalRequire) -> Component:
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
                                           NonConsumableResourceRequire]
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


class Location(object):
    __name: str
    __number: int
    __resources: List[Union[ConsumableResource, NonConsumableResourceProvide]]
    __cost: int

    def __init__(self, name: str, number: int = 1,
                 resources: List[Union[ConsumableResource,
                                       NonConsumableResourceProvide]] = None,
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
                                           NonConsumableResourceProvide]):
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


class Option(Value):
    RUN_ONLY_ZEPHYRUS: str = '--run-only-zephyrus'
    NO_SIMMETRY_BREAKING: str = '--no-simmetry-breaking'
    SOLVER_LEX_GECODE: str = '--solver lex-gecode'


class BindPreference(Value):
    LOCAL: str = 'local'


class Specification(Value):
    TOTAL_COST = 'cost'
    SUM_COMPONENTS = '(sum ?y in components: ?y)'


class Zephyrus(object):
    __components: List[Component]
    __locations: List[Location]
    __specifications: List[Specification]
    __options: List[Option]
    __bind_preferences: List[BindPreference]

    def __init__(self, locations: List[Location] = None,
                 specifications: List[Specification] = None,
                 components: List[Component] = None,
                 options: List[Option] = None,
                 bind_preferences: List[BindPreference] = None):
        """
        The Zephyrus object rapresentation
        :param locations: List of the locations
        :param specifications: Declarative specification, list of the functions
        to be minimized by the optimizer
        :param components: List of the possible components
        :param options: Optional options to pass to the script run.py that runs
        zephyrus and the binding optimizer
        :param bind_preferences: Declarative specification of the preferences
        """
        if components is None:
            components = []
        self.__components = components
        if locations is None:
            locations = []
        self.__locations = locations
        if specifications is None:
            specifications = []
        self.__specifications = specifications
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

    def add_specification(self, specification: Specification) -> Zephyrus:
        """
        Add a new function to minimize
        :param specification: The function to be minimized
        :return: The Zephyrus instace with the new function
        """
        if specification not in self.__specifications:
            self.__specifications.append(specification)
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
                   '; '.join(
                       [s.to_json_string(sep='') for s in
                        self.__specifications]),
                   ','.join([o.to_json_string() for o in self.__options]),
                   ','.join(
                       [b.to_json_string() for b in self.__bind_preferences])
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
            specifications=[Specification(f) for f in
                            d['specification'].split(';')],
            components=[
                Component(
                    name=str(name),
                    resources=[
                        # zephyrus input contains only consumable resources
                        ConsumableResourceRequire(
                            name=res,
                            value=d['components'][name]['resources'][res]
                        ) for res in d['components'][name]['resources']
                    ],
                    provides=[
                        FunctionalProvide(
                            ports=[
                                Port(name=str(i))
                                for i in
                                d['components'][name]['provides'][p]['ports']
                            ],
                            num=d['components'][name]['provides'][p]['num']
                        ) for p in range(len(d['components'][name]['provides']))
                    ] if 'provides' in d['components'][name] else [],
                    requires=[FunctionalRequire(port=Port(name=req),
                                                num=d['components'][name][
                                                    'requires'][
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
