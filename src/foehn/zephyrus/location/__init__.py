from __future__ import annotations

from typing import Union, List

from ... import zephyrus


class NonConsumableResourceProvide(object):
    __resources: List[zephyrus.ConsumableResource]

    def __init__(self, name: str, values: List[Union[str, int]],
                 number: int = 100):
        """
        A non-consumable resource, such as latency or a qualitative attribute.
        :param name: The unique identifier for this resource
        """

        self.__resources = [zephyrus.ConsumableResource(f'{name}_{i}', number)
                            for i
                            in values]

    def zephyrus_json(self):
        """
        A JSON formatted string representation of this object
        :return:
        """
        return ','.join([r.zephyrus_json() for r in self.__resources])


class Location(object):
    __name: str
    __number: int
    __resources: List[
        Union[zephyrus.ConsumableResource, NonConsumableResourceProvide]]
    __cost: int

    def __init__(self,
                 name: str,
                 number: int = 1,
                 resources: List[Union[zephyrus.ConsumableResource,
                                       NonConsumableResourceProvide]] = None,
                 cost: Union[int, float] = 0):
        """
        The representation for a Zephyrus location, an abstraction for cloud
        data center, fog nodes, links and in general every possible entity
        where a component could be deployed.
        :param name: The label for this location
        :param number: Number of locations of this type that are available
        :param resources: Resources provided by this location
        :param cost: Cost of a single element of this location
        """
        if name == '':
            raise IOError
        self.__name = name
        self.__number = number
        if resources is None:
            resources = []
        self.__resources = resources
        self.__cost = int(cost)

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
        return self.__name != other.label()

    def add_resource(self, resource: Union[zephyrus.ConsumableResource,
                                           NonConsumableResourceProvide]):
        """
        Add a resource to this location if not present
        :param resource:
        :return: the location itself
        """
        if resource not in self.__resources:
            self.__resources.append(resource)
        return self

    def zephyrus_json(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"%s\":{\"cost\":%d,\"num\":%d,\"resources\":{%s}}' % (
            self.__name,
            self.__cost,
            self.__number,
            ','.join([r.zephyrus_json() for r in self.__resources])
        )

    def get_name(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__name
