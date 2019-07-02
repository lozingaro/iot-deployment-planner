from __future__ import annotations

from typing import List, Union

from ... import fogtorch
from ... import zephyrus


class ThingLocation(object):
    __name: str
    __thing_type: str
    __x: float
    __y: float
    __fog_node: FogLocation
    __cost: float

    __locations: List[zephyrus.Location]
    __components: List[zephyrus.Component]

    def __init__(self, name: str, fog_node: FogLocation, cost: float,
                 latitude: float = 0.000000, longitude: float = 0.000000,
                 invokes: int = 0):
        self.__name = name
        self.__thing_type = name.strip().split('_')[0].lower()
        self.__x = latitude
        self.__y = longitude
        self.__fog_node = fog_node
        self.__cost = cost

        self.__locations = \
            [
                zephyrus.Location(
                    name=f'{self.__fog_node.name()}'
                    f'_{self.__name}_link_location',
                    number=1,
                    resources=[
                        zephyrus.ConsumableResource(
                            name='distance',
                            value=int(self.distance())
                        )
                    ],
                    cost=0
                )
            ] + [
                zephyrus.Location(
                    name=f'{self.__name}_location',
                    number=1,
                    resources=[
                        zephyrus.ConsumableResource(
                            name='invokes',
                            value=invokes
                        )
                    ],
                    cost=self.__cost * invokes
                )
            ]
        self.__components = []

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
                   self.__x,
                   self.__y,
                   self.__fog_node,
                   self.__cost
               )

    def locations(self) -> List[zephyrus.Location]:
        return self.__locations

    def components(self) -> List[zephyrus.Component]:
        return self.__components

    def distance(self):  # TODO distance is not correct fix it!
        import math
        return math.sqrt(math.pow(self.__y - self.__fog_node.y(), 2) +
                         math.pow(self.__x - self.__fog_node.x(), 2))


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
    __from_node: FogLocation
    __to_node: FogLocation
    __download_requirements: List[LinkRequire]
    __upload_requirements: List[LinkRequire]

    __locations: List[zephyrus.Location]
    __components: List[zephyrus.Component]

    def __init__(self, from_node: FogLocation,
                 to_node: FogLocation,
                 download_requirements: List[LinkRequire] = None,
                 upload_requirements: List[LinkRequire] = None):
        """

        :param from_node:
        :param to_node:
        :param download_requirements:
        :param upload_requirements:
        """
        self.__from_node = from_node
        self.__to_node = to_node
        if download_requirements is None:
            download_requirements = []
        self.__download_requirements = download_requirements
        if upload_requirements is None:
            upload_requirements = []
        self.__upload_requirements = upload_requirements
        self.__locations = [  # TODO finish locations for fog infrastructure
            zephyrus.Location(
                name='tmp',
                number=0,
                resources=[

                ],
                cost=0
            )
        ]
        self.__components = [  # TODO finish components for fog infrastructure
            zephyrus.Component(
                name='tmp',
                resources=[

                ],
                provides=[

                ],
                requires=[

                ],
                conflicts=[

                ]
            )
        ]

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
                   self.__from_node.name(),
                   self.__to_node.name(),
                   ','.join(dr.fogtorch_json() for dr in
                            self.__download_requirements),
                   ','.join(
                       ur.fogtorch_json() for ur in self.__upload_requirements)
               )

    def locations(self) -> List[zephyrus.Location]:
        return self.__locations

    def components(self) -> List[zephyrus.Component]:
        return self.__components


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
    __x: float
    __y: float
    __hardware_provide: List[HardwareProvide]
    __software_provide: List[fogtorch.NamedValue]
    __vm_types: List[fogtorch.NamedValue]

    __locations: List[zephyrus.Location]
    __components: List[zephyrus.Component]

    def __init__(self,
                 name: str,
                 hardware: List[HardwareProvide] = None,
                 latitude: float = 0.000000,
                 longitude: float = 0.000000,
                 software: List[fogtorch.NamedValue] = None,
                 vm_types: List[fogtorch.NamedValue] = None
                 ):
        self.__name = name
        self.__x = latitude
        self.__y = longitude
        if hardware is None:
            hardware = []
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
                number=-1,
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
        self.__components = [
            zephyrus.Component(
                name=i.label(),
                resources=[
                    zephyrus.ConsumableResource(
                        name='ram',
                        value=1
                    ),
                    zephyrus.ConsumableResource(
                        name='storage',
                        value=1
                    )
                ],
                provides=[
                    zephyrus.FunctionalProvide(
                        ports=[
                            zephyrus.Port(
                                name=i.label()
                            )
                        ], num=1
                    )
                ]
            ) for i in self.__software_provide
        ]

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
                   self.__x,
                   self.__y,
                   ',\"vm_ types\":[%s]' % (
                       ','.join([vm.fogtorch_json()
                                 for vm in self.__vm_types]))
                   if len(self.__vm_types) else ''
               )

    def locations(self) -> List[zephyrus.Location]:
        return self.__locations

    def components(self) -> List[zephyrus.Component]:
        return self.__components

    def x(self):
        return self.__x

    def y(self):
        return self.__y

    def name(self):
        return self.__name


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
            # TODO add distance resource to link location
            for j in i.locations():
                locations.append(j)

        return locations

    def components(self) -> List[zephyrus.Component]:
        components = []
        for i in self.__clouds:
            for j in i.components():
                components.append(j)
        for i in self.__fogs:
            for j in i.components():
                components.append(j)
        for i in self.__things:
            for j in i.components():
                components.append(j)
        for i in self.__links:
            for j in i.components():
                components.append(j)

        return components
