from __future__ import annotations

import sys

from .component import *
from .location import *


class Port(object):
    __label: str

    def __init__(self, name: str):
        """
        This is a functional entity, could be a requirement or a provision.
        :param name: The name associated with this port, unique identifier
        """
        self.__label = '_'.join(name.strip().split()).lower()

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__label == other.get_name()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__label != other.get_label()

    def zephyrus_json(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\"' % self.__label

    def get_name(self) -> str:
        return self.__label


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

    def zephyrus_json(self):
        """
        A JSON formatted string representation of this object
        :return:
        """
        return '\"%s\":%d' % (self._label, self._value)


class ConsumableResourceProvide(ConsumableResource):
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

    def zephyrus_json(self):
        """
        A JSON formatted string representation of this object
        :return:
        """
        return '\"%s\":%d' % (self._label, self._value)


class StringValue(object):
    __value: str
    TOTAL_COST = 'cost'
    SUM_COMPONENTS = '(sum ?y in components: ?y)'
    LOCAL: str = 'local'
    RUN_ONLY_ZEPHYRUS: str = '--run-only-zephyrus'
    NO_SIMMETRY_BREAKING: str = '--no-simmetry-breaking'
    SOLVER_LEX_GECODE: str = '--solver lex-gecode'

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

    def zephyrus_json(self, sep = '\"') -> str:
        return f'{sep}{self.__value}{sep}'


class Zephyrus(object):
    __components: List[Component]
    __locations: List[Location]
    __specifications: List[StringValue]
    __options: List[StringValue]
    __bind_preferences: List[StringValue]

    def __init__(self, locations: List[Location] = None,
                 specifications: List[StringValue] = None,
                 components: List[Component] = None,
                 options: List[StringValue] = None,
                 bind_preferences: List[StringValue] = None):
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

    def add_component(self, new_component: Component) -> Zephyrus:
        """
        Add a new component to this Zephyrus instance
        :param new_component: The component to be added
        :return: The Zephyrus instance with the new component
        """
        if new_component not in self.__components:
            self.__components.append(new_component)
        return self

    def add_location(self, new_location: Location) -> Zephyrus:
        """
        Add a new location to this Zephyrus instance
        :param new_location: The location to be added
        :return: The Zephyrus instance with the new location
        """
        if new_location not in self.__locations:
            self.__locations.append(new_location)
        return self

    def add_bind_preference(self,
                            bind_preference: StringValue) -> Zephyrus:
        """
        Add a new bind preference to this Zephyrus instance
        :param bind_preference: The bind preference to be added
        :return: The Zephyrus instance with the new bound preference
        """
        if bind_preference not in self.__bind_preferences:
            self.__bind_preferences.append(bind_preference)
        return self

    def add_option(self, option: StringValue) -> Zephyrus:
        """
        Add a new option to this Zephyrus instace
        :param option: The option to be added
        :return: The Zephyrus instance with the new option
        """
        if option not in self.__options:
            self.__options.append(option)
        return self

    def add_specification(self, specification: StringValue) -> Zephyrus:
        """
        Add a new function to minimize
        :param specification: The function to be minimized
        :return: The Zephyrus instace with the new function
        """
        if specification not in self.__specifications:
            self.__specifications.append(specification)
        return self

    def zephyrus_json(self) -> str:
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
                   ','.join([c.zephyrus_json() for c in self.__components]),
                   ','.join([l.zephyrus_json() for l in self.__locations]),
                   '; '.join([s.zephyrus_json(sep='') for s in
                              self.__specifications]),
                   ','.join([o.zephyrus_json() for o in self.__options]),
                   ','.join([b.zephyrus_json() for b in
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
            specifications=[StringValue(f) for f in
                            d['specification'].split(';')],
            components=[
                Component(
                    name=str(name),
                    resources=[
                        # zephyrus input contains only consumable resources
                        ConsumableResource(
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
            options=[StringValue(str(o)) for o in
                     d['options']] if 'options' in d else [],
            bind_preferences=[StringValue(str(b)) for b in d[
                'bind preferences']] if 'bind preference' in d else []
        )
