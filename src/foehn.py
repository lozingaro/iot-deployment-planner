from __future__ import annotations

import math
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

    def to_json_string(self):
        """
        A JSON formatted string representation of this object, should be
        defined in a more refined (sub)class TODO
        :return:
        """
        return '\"%s\":%d' % (self._label, self._value)


# TODO fix range values to exclude first step from min value and include max value
class ProvideNonConsumableResource(object):
    __resources: List[ConsumableResource]

    def __init__(self, name: str, max_value: int, min_value: int = 0,
                 step: int = None, number: int = 100):
        """
        A non-consumable resource, such as latency or a qualitative attribute.
        It is worth to notice that the strategy to handle non-consumable
        resources only takes into account a subset of possible values for
        this resource. E.g. 0 < latency <= 50 would end up in a set of values
        for the latency ranging from 10 to 50 in a logarithmic fashion ->
        latency_10 = 100, latency_20 = 100, etc. (100 is the default value for
        the number of components).
        :param name: The unique identifier for this resource
        :param min_value: minimum value that the resource can have
        :param max_value: maximum value possible for this resource
        :param step: Optional step for the range that creates consumable
        resources out of this non-consumable one
        """
        start = min_value
        stop = max_value

        if step is None:
            step = int(10 ** math.log10(max_value / int(str(max_value)[0])))

        self.__resources = [
            ConsumableResource(f'{name}_{i}', number) for i in
            range(start, stop, step)
        ]

    def to_json_string(self):
        """
        A JSON formatted string representation of this object, should be
        defined in a more refined (sub)class TODO
        :return:
        """
        return ','.join([r.to_json_string() for r in self.__resources])


class RequireNonConsumableResource(object):
    _label: str
    _value: int

    def __init__(self, name: str, value: int):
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

    def to_json_string(self):
        """
        A JSON formatted string representation of this object, should be
        defined in a more refined (sub)class TODO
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
