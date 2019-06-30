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

    def locations(self) -> List[zephyrus.Location]:
        return []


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


class LinkLocation(object):  # TODO add distance to link resources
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

    def locations(self) -> List[zephyrus.Location]:
        return []


class HardwareProvide(object):
    __label: str
    __value: int
    __cost: float

    def __init__(self, name: str, value: int, cost: float):
        self.__label = '_'.join(name.strip().split()).lower()
        self.__value = value
        self.__cost = cost

    def label(self):
        return self.__label

    def value(self):
        return self.__value

    def cost(self):
        return self.__cost


class FogLocation(object):
    __name: str
    __latitude: float
    __longitude: float
    __hardware_provide: List[HardwareProvide]
    __software_provide: List[fogtorch.NamedValue]
    __vm_types: List[fogtorch.NamedValue]

    __locations: List[zephyrus.Location]

    def __init__(self,
                 name: str,
                 hardware: List[HardwareProvide],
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
        if self.__vm_types:
            self.__locations = [zephyrus.Location(
                name=f'{self.__name}_{i.label()}',
                number=1,
                resources=[
                    zephyrus.ConsumableResource(
                        name=hp.label(),
                        value=fogtorch.VM_TYPES[i.label()][hp.label()]
                    ) for hp in self.__hardware_provide
                ],
                cost=sum([j.value() for j in self.__software_provide]) + sum([
                    fogtorch.VM_TYPES[i.label()][hp.label()] * hp.cost() for hp
                    in self.__hardware_provide
                ]) + i.value()
            ) for i in self.__vm_types]
        else:
            self.__locations = [zephyrus.Location(
                name=self.__name,
                number=1,
                resources=[
                    zephyrus.ConsumableResource(
                        name=i.label(),
                        value=i.value()
                    ) for i in self.__hardware_provide
                ],
                cost=sum([i.value() * i.cost() for i in
                          self.__hardware_provide]) + sum(
                    [j.value() for j in self.__software_provide])
            )]
        # TODO add software components for every software provided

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
                   ','.join(
                       ['\"%s\":%d, \"%s\":%.1f' % (
                           hp.label(),
                           hp.value(),
                           f'{hp.label()}_cost',
                           hp.cost()
                       ) for hp in self.__hardware_provide]),
                   self.__latitude,
                   self.__longitude,
                   ',\"vm_ types\":[%s]' % (
                       ','.join([vm.fogtorch_json()
                                 for vm in self.__vm_types]))
                   if len(self.__vm_types) else ''
               )

    def locations(self):
        return self.__locations


class FogInfrastructure(object):
    __clouds: List[FogLocation]
    __fogs: List[FogLocation]
    __links: List[LinkLocation]
    __things: List[ThingLocation]

    def __init__(self, clouds: List[FogLocation] = None,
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

    # TODO finish locations for fog infrastructure
    def locations(self) -> List[zephyrus.Location]:
        locations = []
        for i in self.__clouds:
            for j in i.locations():
                locations.append(j)
        for i in self.__fogs:
            for j in i.locations():
                locations.append(j)
        for i in self.__things:
            for j in i.locations():
                locations.append(j)
        for i in self.__links:
            for j in i.locations():
                locations.append(j)

        return locations

    # TODO finish components for fog infrastructure
    def components(self) -> List[zephyrus.Component]:
        return []
