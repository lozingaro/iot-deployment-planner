from __future__ import annotations

from typing import List, Union, Tuple

from ..zephyrus import Port


class ThingNode(object):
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

    def to_json_string(self) -> str:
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

    def to_json_string(self) -> str:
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


class LinkRequirement(object):
    __qos_profile: QosProfile
    __percentage: float

    def __init__(self, qos_profile: QosProfile, percentage: float):
        """

        :param qos_profile:
        :param percentage:
        """
        self.__qos_profile = qos_profile
        self.__percentage = percentage

    def to_json_string(self):
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"qos\":{%s},' \
               '\"percentage\":%.1f' \
               '}' % (
                   self.__qos_profile.to_json_string(),
                   self.__percentage
               )


class InfrastructureLink(object):
    __from_node_name: str
    __to_node_name: str
    __download_requirements: List[LinkRequirement]
    __upload_requirements: List[LinkRequirement]

    def __init__(self, from_node_name: str, to_node_name: str,
                 download_requirements: List[LinkRequirement] = None,
                 upload_requirements: List[LinkRequirement] = None):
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

    def to_json_string(self) -> str:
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
                   ','.join(dr.to_json_string() for dr in
                            self.__download_requirements),
                   ','.join(
                       ur.to_json_string() for ur in self.__upload_requirements)
               )


class InstalledSoftware(object):
    __name: str
    __cost: float

    def __init__(self, name: str, cost: float):
        """

        :param name:
        :param cost:
        """
        self.__name = name
        self.__cost = cost

    def to_json_string(self):
        """

        :param self:
        :return:
        """
        return '[\"%s\",%.1f]' % (self.__name, self.__cost)


class HardwareConfiguration(object):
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

    def to_json_string(self):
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


class CloudNode(Port):
    __hardware_configuration: HardwareConfiguration
    __latitude: float
    __longitude: float
    __installed_software: List[InstalledSoftware]
    __vm_types: List[Tuple[str, float]]

    def __init__(self, name: str, hardware: HardwareConfiguration,
                 x: float = 0.000000, y: float = 0.000000,
                 software: List[InstalledSoftware] = None,
                 vm_types: List[Tuple[str, float]] = None):
        super().__init__(name)
        self.__latitude = x
        self.__longitude = y
        self.__hardware_configuration = hardware
        if software is None:
            software = []
        self.__installed_software = software
        if vm_types is None:
            vm_types = []
        self.__vm_types = vm_types

    def to_json_string(self):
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
                   self.get_name(),
                   ','.join(
                       [s.to_json_string() for s in self.__installed_software]),
                   self.__hardware_configuration.to_json_string(),
                   self.__latitude,
                   self.__longitude,
                   ',\"vm_types\":[%s]' % (
                       ','.join(['[\"%s\",%.1f]' % (vm[0], vm[1]) for vm in
                                 self.__vm_types])) if len(
                       self.__vm_types) else ''
               )


class FogNode(Port):
    __hardware_configuration: HardwareConfiguration
    __latitude: float
    __longitude: float
    __installed_software: List[InstalledSoftware]

    def __init__(self, name: str, hardware: HardwareConfiguration,
                 x: float = 0.000000,
                 y: float = 0.000000,
                 software: List[InstalledSoftware] = None):
        super().__init__(name)
        self.__latitude = x
        self.__longitude = y
        self.__hardware_configuration = hardware
        if software is None:
            software = []
        self.__installed_software = software

    def to_json_string(self):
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
                   self.get_name(),
                   ','.join(
                       [s.to_json_string() for s in self.__installed_software]),
                   self.__hardware_configuration.to_json_string(),
                   self.__latitude,
                   self.__longitude
               )


class FogInfrastructure(object):
    __cloud_nodes: List[CloudNode]
    __fog_nodes: List[FogNode]
    __communication_links: List[InfrastructureLink]
    __things: List[ThingNode]

    def __init__(self, cloud_nodes: List[Port] = None,
                 fog_nodes: List[Port] = None,
                 links: List[InfrastructureLink] = None,
                 things: List[ThingNode] = None):
        """
        Object representation of the IoT infrastructure, made up of a set of
        cloud or fog nodes, links, and things
        :param cloud_nodes: Clouds nodes
        :param fog_nodes: Fog nodes
        :param links: Communication links
        :param things: The set of sensor/actuators devices
        """
        if cloud_nodes is None:
            cloud_nodes = []
        self.__cloud_nodes = cloud_nodes
        if fog_nodes is None:
            fog_nodes = []
        self.__fog_nodes = fog_nodes
        if links is None:
            links = []
        self.__communication_links = links
        if things is None:
            things = []
        self.__things = things

    def to_fogtorch_json_string(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"nodes\":{\"cloud\":[%s],\"fog\":[%s]},' \
               '\"links\":[%s],' \
               '\"things\":[%s]' % (
                   ','.join([c.to_json_string() for c in self.__cloud_nodes]),
                   ','.join([f.to_json_string() for f in self.__fog_nodes]),
                   ','.join([l.to_json_string() for l in
                             self.__communication_links]),
                   ','.join([t.to_json_string() for t in self.__things]),
               )
