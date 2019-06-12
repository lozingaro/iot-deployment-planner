from __future__ import annotations

import sys
from abc import ABC, abstractmethod
from typing import Union, List


class Node(object):
    _name: str

    def __init__(self, name: str):
        self._name = name

    def get_name(self):
        return self._name


class Resource(ABC):
    @abstractmethod
    def to_json_string(self): pass


class ConsumableResource(Resource):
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


class NonConsumableResource(Resource):
    __resources: List[ConsumableResource]

    def __init__(self, name: str, min_value: int, max_value: int):
        """
        A non-consumable resource is mapped as a list of (consumable) resources
        the have values range from min to a max. TODO needs to be revised.
        :param name: The name of this resource
        :param min_value: The miminum value that the resource can have
        :param max_value: The maximum value that the resource can have
        """
        self.__resources = []
        for i in range(min_value, max_value + 1,
                       int((max_value - min_value) / 2)):
            self.__resources.append(ConsumableResource(f'{name}_{i}', i))

    def to_json_string(self):
        """
        A valid JSON formatted representation of this object
        :return: The JSON formatted string
        """
        return ','.join([res.to_json_string() for res in self.__resources])


class CommunicationLink(object):
    _from: Node
    _to: Node
    _resources: List[ConsumableResource]

    def __init__(self, from_node: Node, to_node: Node,
                 resources: List[ConsumableResource]):
        """
        A communication link is a directed edge between two nodes,
        with its associated set of resources, e.g. a link from node A to
        node B is different from a link from node B to node A
        :param from_node: The node where the communication starts
        :param to_node: The arrival node of the communication
        :param resources: The resources consumed by the communication
        """
        self._from = from_node
        self._to = to_node
        self._resources = resources
