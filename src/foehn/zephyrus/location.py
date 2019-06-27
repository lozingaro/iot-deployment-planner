from __future__ import annotations
import sys
from typing import Union, List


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
