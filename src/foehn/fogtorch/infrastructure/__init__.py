from __future__ import annotations

from typing import List, Union

from ... import fogtorch
from ... import zephyrus


class ThingLocation(object):
    __name: str
    __thing_type: str
    __latitude: float
    __longitude: float
    __fog_node: str
    __cost: float

    def __init__(self, name: str, thing_type: str, fog_node: str, cost: float,
                 x: float = 0.000000, y: float = 0.000000):
        self.__name = name
        self.__thing_type = thing_type
        self.__latitude = x
        self.__longitude = y
        self.__fog_node = fog_node
        self.__cost = cost

    def fogtorch_json(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"name\":\"%s\",' \
               '\"type\":\"%s\",' \
               '\"x\":%.6f,' \
               '\"y\":%.6f,' \
               '\"fog_node\":\"%s\",' \
               '\"cost\":%.2f' \
               '}' % (
                   self.__name,
                   self.__thing_type,
                   self.__latitude,
                   self.__longitude,
                   self.__fog_node,
                   self.__cost
               )


class QosProfile(object):
    __latency: Union[int, str]
    __bandwidth: float

    def __init__(self, latency: Union[int, str], bandwidth: float):
        """
        A Quality of Service profile defines minimum latency and bandwitdh
        available for a specific service
        :param latency: The connection link medium latency
        :param bandwidth: The connection link data transer rate
        """
        self.__latency = latency
        self.__bandwidth = bandwidth

    def fogtorch_json(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        if isinstance(self.__latency, int):
            return '\"latency\":%d,' \
                   '\"bandwidth\":%.1f' % (
                       self.__latency,
                       self.__bandwidth
                   )
        else:
            return '\"latency\":\"%s\",' \
                   '\"bandwidth\":%.1f' % (
                       self.__latency,
                       self.__bandwidth
                   )


class LinkRequire(object):
    __qos_profile: QosProfile
    __percentage: float

    def __init__(self, qos_profile: QosProfile, percentage: float):
        """

        :param qos_profile:
        :param percentage:
        """
        self.__qos_profile = qos_profile
        self.__percentage = percentage

    def fogtorch_json(self):
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"qos\":{%s},' \
               '\"percentage\":%.1f' \
               '}' % (
                   self.__qos_profile.fogtorch_json(),
                   self.__percentage
               )


class LinkLocation(object):
    __from_node_name: str
    __to_node_name: str
    __download_requirements: List[LinkRequire]
    __upload_requirements: List[LinkRequire]

    def __init__(self, from_node_name: str, to_node_name: str,
                 download_requirements: List[LinkRequire] = None,
                 upload_requirements: List[LinkRequire] = None):
        """

        :param from_node_name:
        :param to_node_name:
        :param download_requirements:
        :param upload_requirements:
        """
        self.__from_node_name = from_node_name
        self.__to_node_name = to_node_name
        if download_requirements is None:
            download_requirements = []
        self.__download_requirements = download_requirements
        if upload_requirements is None:
            upload_requirements = []
        self.__upload_requirements = upload_requirements

    def fogtorch_json(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"from\":\"%s\",' \
               '\"to\":\"%s\",' \
               '\"download\":[%s],' \
               '\"upload\":[%s]' \
               '}' % (
                   self.__from_node_name,
                   self.__to_node_name,
                   ','.join(dr.fogtorch_json() for dr in
                            self.__download_requirements),
                   ','.join(
                       ur.fogtorch_json() for ur in self.__upload_requirements)
               )


class HardwareProvide(object):
    __cores: int
    __cores_cots: float
    __ram: int
    __ram_cost: float
    __storage: int
    __storage_cost: float

    def __init__(self, cores: int, cores_cost: float, ram: int, ram_cost: float,
                 storage: int, storage_cost: float):
        """

        :param cores:
        :param cores_cost:
        :param ram:
        :param ram_cost:
        :param storage:
        :param storage_cost:
        """
        self.__cores = cores
        self.__cores_cots = cores_cost
        self.__ram = ram
        self.__ram_cost = ram_cost
        self.__storage = storage
        self.__storage_cost = storage_cost

    def fogtorch_json(self):
        """

        :return:
        """
        return '\"cores\":%d,' \
               '\"cores_cost\":%.1f,' \
               '\"ram\":%d,' \
               '\"ram_cost\":%.1f,' \
               '\"storage\":%d,' \
               '\"storage_cost\":%.1f' % (
                   self.__cores,
                   self.__cores_cots,
                   self.__ram,
                   self.__ram_cost,
                   self.__storage,
                   self.__storage_cost
               )


class FogLocation(object):
    __name: str
    __hardware_configuration: HardwareProvide
    __latitude: float
    __longitude: float
    __installed_software: List[fogtorch.NamedValue]

    def __init__(self,
                 name: str,
                 hardware: HardwareProvide,
                 x: float = 0.000000,
                 y: float = 0.000000,
                 software: List[fogtorch.NamedValue] = None
                 ):
        self.__name = name
        self.__latitude = x
        self.__longitude = y
        self.__hardware_configuration = hardware
        if software is None:
            software = []
        self.__installed_software = software

    def fogtorch_json(self):
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"name\":\"%s\",' \
               '\"software\":[%s],' \
               '\"hardware\":{%s},' \
               '\"x\":%.6f,' \
               '\"y\":%.6f' \
               '}' % (
                   self.__name,
                   ','.join(
                       [s.fogtorch_json() for s in self.__installed_software]),
                   self.__hardware_configuration.fogtorch_json(),
                   self.__latitude,
                   self.__longitude
               )


class CloudLocation(object):
    __name: str
    __latitude: float
    __longitude: float
    __hardware_provide: HardwareProvide
    __software_provide: List[fogtorch.NamedValue]
    __vm_types: List[fogtorch.NamedValue]

    def __init__(self,
                 name: str,
                 hardware: HardwareProvide,
                 x: float = 0.000000,
                 y: float = 0.000000,
                 software: List[fogtorch.NamedValue] = None,
                 vm_types: List[fogtorch.NamedValue] = None
                 ):
        self.__name = name
        self.__latitude = x
        self.__longitude = y
        self.__hardware_provide = hardware
        if software is None:
            software = []
        self.__software_provide = software
        if vm_types is None:
            vm_types = []
        self.__vm_types = vm_types
        self.__cloud_locations = [zephyrus.Location(
            name=self.__name,
            number=1,
            resources=[

            ],
            cost=i.get_value() + sum(
                [j.get_value() for j in self.__software_provide])
        ) for i in self.__vm_types]

    def fogtorch_json(self):
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"name\":\"%s\",' \
               '\"software\":[%s],' \
               '\"hardware\":{%s},' \
               '\"x\":%.6f,' \
               '\"y\":%.6f' \
               '%s' \
               '}' % (
                   self.__name,
                   ','.join(
                       [s.fogtorch_json() for s in self.__software_provide]),
                   self.__hardware_provide.fogtorch_json(),
                   self.__latitude,
                   self.__longitude,
                   ',\"vm_ types\":[%s]' % (
                       ','.join([vm.fogtorch_json()
                                 for vm in self.__vm_types]))
                   if len(self.__vm_types) else ''
               )


class FogInfrastructure(object):
    __clouds: List[CloudLocation]
    __fogs: List[FogLocation]
    __links: List[LinkLocation]
    __things: List[ThingLocation]

    def __init__(self, clouds: List[CloudLocation] = None,
                 fogs: List[FogLocation] = None,
                 links: List[LinkLocation] = None,
                 things: List[ThingLocation] = None):
        """
        Object representation of the system infrastructure, made up of a set of
        cloud or fog nodes, links, and things
        :param clouds: Clouds nodes
        :param fogs: Fog nodes
        :param links: Communication links
        :param things: The set of sensor/actuators devices
        """
        if clouds is None:
            clouds = []
        self.__clouds = clouds
        if fogs is None:
            fogs = []
        self.__fogs = fogs
        if links is None:
            links = []
        self.__links = links
        if things is None:
            things = []
        self.__things = things

    def fogtorch_json(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"nodes\":' \
               '{' \
               '\"cloud\":[%s],' \
               '\"fog\":[%s]' \
               '},' \
               '\"links\":[%s],' \
               '\"things\":[%s]' % (
                   ','.join([c.fogtorch_json() for c in self.__clouds]),
                   ','.join([f.fogtorch_json() for f in self.__fogs]),
                   ','.join([l.fogtorch_json() for l in self.__links]),
                   ','.join([t.fogtorch_json() for t in self.__things]),
               )
