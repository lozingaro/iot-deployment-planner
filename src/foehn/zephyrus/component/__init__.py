from __future__ import annotations

from typing import Union, List

from ... import zephyrus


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
        return self._label != other.label()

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


class FunctionalRequire(object):
    __port: zephyrus.Port
    __number: int

    def __init__(self, port: zephyrus.Port, num: int = -1):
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
        return self.__port.get_name() != other.get_port().label()

    def zephyrus_json(
            self) -> str:  # TODO change all to_json_string -> zephyrus_json
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '%s:%d' % (
            self.__port.zephyrus_json(),
            self.__number
        )

    def get_port(self):
        """

        :return:
        """
        return self.__port


class FunctionalProvide(object):
    __number: int
    __ports: List[zephyrus.Port]

    def __init__(self, ports: List[zephyrus.Port], num: int = -1):
        """
        Provide (multi)ports
        :param ports: List of provide components
        :param num: Number associated to a provide port (-1 for infinite)
        """
        self.__number = num
        self.__ports = ports

    def add_port(self, port: zephyrus.Port) -> FunctionalProvide:
        """
        Add a port to this provide object
        :param port: The port to be added
        :return: The provide instance with new port
        """
        if port not in self.__ports:
            self.__ports.append(port)
        return self

    def zephyrus_json(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{\"num\":%d,\"ports\":[%s]}' % (
            self.__number,
            ','.join([p.zephyrus_json() for p in self.__ports])
        )


class Component(object):
    __label: str
    __resources: List[
        Union[zephyrus.ConsumableResource, NonConsumableResourceRequire]]
    __provides: List[FunctionalProvide]
    __requires: List[FunctionalRequire]
    __conflicts: List[zephyrus.Port]

    def __init__(self, name: str, resources: List[Union[
        zephyrus.ConsumableResource,
        NonConsumableResourceRequire]],
                 provides: List[FunctionalProvide] = None,
                 requires: List[FunctionalRequire] = None,
                 conflicts: List[zephyrus.Port] = None):
        """

        :param name: The label for this component
        :param resources: Resources consumed by the component
        """
        if name == '':
            raise IOError
        self.__label = '_'.join(name.strip().split()).lower()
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
            return self.__label == other.name()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__label != other.label()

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

    def add_conflict(self, conflict: zephyrus.Port) -> Component:
        """
        Add a conflict to this component
        :param conflict: The conflict label
        :return: The component itself
        """
        if conflict not in self.__conflicts:
            self.__conflicts.append(conflict)
        return self

    def add_resource(self, resource: Union[zephyrus.ConsumableResource,
                                           NonConsumableResourceRequire]
                     ) -> Component:
        """

        :param resource:
        :return:
        """
        if resource not in self.__resources:
            self.__resources.append(resource)
        return self

    def zephyrus_json(self) -> str:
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
                   self.__label,
                   ','.join([p.zephyrus_json() for p in self.__provides]),
                   ','.join([req.zephyrus_json() for req in self.__requires]),
                   ','.join([c.zephyrus_json() for c in self.__conflicts]),
                   ','.join([res.zephyrus_json() for res in
                             self.__resources])
               )

    def name(self) -> str:
        """
        Method to access private attribute
        :return: The label associated with this obejct
        """
        return self.__label
