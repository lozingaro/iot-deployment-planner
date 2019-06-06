from __future__ import annotations
from typing import List


class Node(object):
    pass


class Link(object):
    __from: str
    __to: str
    __latency: int
    __upload_bandwidth: float
    __download_bandwidth: float

    def to_json_string(self):
        pass


class ThingRequirement(object):
    def __init__(self, name: str = None, thing_type: str = None,
                 x: float = None,
                 y: float = None, fog_node: str = None, cost: int = None):
        self.name = name
        self.type = thing_type
        self.x = x
        self.y = y
        self.fog_node = fog_node
        self.cost = cost

    def get_json_string(self):
        pass


class Infrastructure(object):
    def __init__(self, nodes: List[Node] = None, links: List[Link] = None,
                 things: List[ThingRequirement] = None):
        self.nodes = nodes
        self.links = links
        self.things = things

    def to_json_string(self):
        pass


class HardwareRequirement(object):
    __name: str
    __value: float

    def to_json_string(self):
        pass


class SoftwareRequirement(object):
    __name: str

    def __init__(self, name: str):
        """

        :param name:
        """
        self.__name = name

    def to_json_string(self) -> str:
        """

        :return:
        """
        return '%s' % self.__name


class SoftwareComponent(object):
    __name: str
    __software: List[SoftwareRequirement]
    __hardware: List[HardwareRequirement]
    __things: List[ThingRequirement]

    def __init__(self, name: str, software: List[SoftwareRequirement] = None,
                 hardware: List[HardwareRequirement] = None,
                 things: List[ThingRequirement] = None):
        """

        :param name:
        :param software:
        :param hardware:
        :param things:
        """
        self.__name = name
        if software is None:
            software = []
        self.__software = software
        if hardware is None:
            hardware = []
        self.__hardware = hardware
        if things is None:
            things = []
        self.__things = things

    def to_json_string(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"name\": %s,' \
               '\"software\":[%s],' \
               '\"hardware\":{%s},' \
               '\"things\":[%s]' % (
                   self.__name,
                   ','.join([s.to_json_string() for s in self.__software]),
                   ','.join([h.to_json_string() for h in self.__hardware]),
                   ','.join([t.get_json_string() for t in self.__things])
               )


class Application(object):
    __components: List[SoftwareComponent]
    __links: List[Link]

    def __init__(self, components: List[SoftwareComponent] = None,
                 links: List[Link] = None):
        if links is None:
            links = []
        self.__links = links
        if components is None:
            components = []
        self.__components = components

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"components\":[%s],' \
               '\"links\":[%s]' % (
                   ','.join([c.to_json_string() for c in self.__components]),
                   ','.join([l.to_json_string() for l in self.__links])
               )


class FogTorch(object):
    __infrastructure: Infrastructure
    __application: Application

    def __init__(self, infrastructure: Infrastructure,
                 application: Application):
        """

        :param infrastructure:
        :param application:
        """
        self.__infrastructure = infrastructure
        self.__application = application

    def to_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"infrastructure\":{%s},' \
               '\"application\":{%s}' \
               '}' % (self.__infrastructure.to_json_string(),
                      self.__application.to_json_string())
