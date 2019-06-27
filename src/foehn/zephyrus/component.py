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
