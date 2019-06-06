from __future__ import annotations
from typing import List, Union


class Node(object):
    pass


class Thing(object):

    def __init__(self, name: str = None, thing_type: str = None,
                 x: float = None,
                 y: float = None, fog_node: str = None, cost: int = None):
        self.name = name
        self.type = thing_type
        self.x = x
        self.y = y
        self.fog_node = fog_node
        self.cost = cost

    def get_json_string(self) -> str:
        return '{}'


class InfrastructureLink(object):
    pass


class Infrastructure(object):
    def __init__(self, nodes: List[Node] = None,
                 links: List[InfrastructureLink] = None,
                 things: List[ThingRequirement] = None):
        self.nodes = nodes
        self.links = links
        self.things = things

    def to_json_string(self):
        pass


class QosProfile(object):
    pass


class ThingRequirement(object):
    __name: str
    __qos_profile: QosProfile
    __invokes: int

    def __init__(self, name: str, qos_profile: QosProfile, invokes: int = 0):
        self.__name = name
        self.__qos_profile = qos_profile
        self.__invokes = invokes

    def get_json_string(self) -> str:
        return '{}'


class HardwareRequirement(object):
    __name: str
    __value: Union[float, str]

    def __init__(self, name: str, value: Union[float, str]):
        """

        :param name:
        :param value:
        """
        self.__name = name
        self.__value = value

    def to_json_string(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        if isinstance(self.__value, float):
            return '\"%s\":%.1f' % (self.__name, self.__value)
        else:
            return '\"%s\":\"%s\"' % (self.__name, self.__value)


class SoftwareRequirement(object):
    __name: str

    def __init__(self, name: str):
        """
        The object representation of a software requirement, for the time being
        a software requirement is identified just by its name
        :param name: The software component name required
        """
        self.__name = name

    def to_json_string(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '%s' % self.__name


class ApplicationLink(object):
    __from_node: str
    __to_node: str
    __latency: int
    __upload_bandwidth: float
    __download_bandwidth: float

    def __init__(self, from_node: str, to_node: str, latency: int,
                 upload_bandwidth: float, download_bandwidth: float):
        """

        :param from_node:
        :param to_node:
        :param latency:
        :param upload_bandwidth:
        :param download_bandwidth:
        """
        self.__from_node = from_node
        self.__to_node = to_node
        self.__latency = latency
        self.__upload_bandwidth = upload_bandwidth
        self.__download_bandwidth = download_bandwidth

    def to_json_string(self):
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"from\":\"%s\",' \
               '\"to\":\"%s\",' \
               '\"latency\":%d,' \
               '\"up\":%.1f,' \
               '\"down\":%.1f' \
               '}' % (
                   self.__from_node,
                   self.__to_node,
                   self.__latency,
                   self.__upload_bandwidth,
                   self.__download_bandwidth
               )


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
        return '\"name\":\"%s\",' \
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
    __links: List[ApplicationLink]

    def __init__(self, components: List[SoftwareComponent] = None,
                 links: List[ApplicationLink] = None):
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

    @staticmethod
    def from_dict(d: dict) -> object:
        """
        Compose a new instance of a fogtorch starting from a dict, it sould be
        tipically used in combinatin with json formatted file reading
        :param d: the dictionary (e.g. using json.loads(filepath)
        :return: a new FogTorch instanced object
        """
        pass
