from __future__ import annotations

import math
import sys
from abc import ABC, abstractmethod
from typing import Union, List


class FunctionalRequirement(object):
    __name: str

    def __init__(self, name: str):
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


class NonFunctionalRequirement(ABC):
    @abstractmethod
    def to_json_string(self): pass


class Resource(NonFunctionalRequirement):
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
        return '\"%s\":%d' % (self._label, self._value)


class FunctionalProvisioning(object):
    __name: str

    def __init__(self, name: str):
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


class NonFunctionalProvisioning(ABC):
    @abstractmethod
    def to_json_string(self): pass


class ConsumableResource(NonFunctionalProvisioning):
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

    def to_json_string(self):
        return '\"%s\":%d' % (self._label, self._value)


class NonConsumableResource(NonFunctionalProvisioning):
    __resources: List[ConsumableResource]

    def __init__(self, name: str, min_value: int, max_value: int,
                 step: int = None):
        if step is None:
            step = int(10 ** math.log10(max_value / int(str(max_value)[0])))
        self.__resources = [
            ConsumableResource(f'{name}_{i}', 100) for i in
            range(min_value, max_value, step)
        ]

    def to_json_string(self):
        return ','.join([r.to_json_string() for r in self.__resources])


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
