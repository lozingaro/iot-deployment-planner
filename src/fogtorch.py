from __future__ import annotations

from typing import List, Union, Tuple

from zephyrus import Zephyrus


class Thing(object):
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


class Node(object):
    __name: str
    __hardware_configuration: HardwareConfiguration
    __latitude: float
    __longitude: float
    __installed_software: List[InstalledSoftware]
    __vm_types: List[Tuple[str, float]]

    def __init__(self, name: str,
                 hardware: HardwareConfiguration,
                 x: float = 0.000000,
                 y: float = 0.000000,
                 software: List[InstalledSoftware] = None,
                 vm_types: List[Tuple[str, float]] = None):
        """

        :type name: str
        :type software: List[InstalledSoftware]
        :type hardware: HardwareConfiguration
        :param name:
        :param software:
        :param hardware:
        """
        self.__name = name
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
                   self.__name,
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
        if isinstance(self.__latency, float):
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


class ThingRequirement(object):
    __name: str
    __qos_profile_to: QosProfile
    __qos_profile_from: QosProfile
    __invokes: int

    def __init__(self, name: str, qos_profile_to: QosProfile,
                 qos_profile_from: QosProfile, invokes: int = 0):
        """
        The object representation of a thing requirement
        :param name: The name for this requirement (must be univoque)
        :param qos_profile_to: The upload QoS profile
        :param qos_profile_from: The download QoS profile
        :param invokes: The number of invocations per day
        """
        self.__name = name
        self.__qos_profile_to = qos_profile_to
        self.__qos_profile_from = qos_profile_from
        self.__invokes = invokes

    def get_json_string(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"name\":\"%s\",' \
               '\"qos\":{\"to\":{%s},\"from\":{%s}},' \
               '\"invokes\":%d' \
               '}' % (
                   self.__name,
                   self.__qos_profile_to.to_json_string(),
                   self.__qos_profile_from.to_json_string(),
                   self.__invokes
               )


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
        return '\"%s\"' % self.__name


class CommunicationLink(object):
    __from_node_name: str
    __to_node_name: str
    __latency: int
    __bandwidth: Tuple[float, float]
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
        self.__from_node_name = from_node
        self.__to_node_name = to_node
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
                   self.__from_node_name,
                   self.__to_node_name,
                   self.__latency,
                   self.__upload_bandwidth,
                   self.__download_bandwidth
               )


class ApplicationComponent(object):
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
        return '{' \
               '\"name\":\"%s\",' \
               '\"software\":[%s],' \
               '\"hardware\":{%s},' \
               '\"things\":[%s]' \
               '}' % (
                   self.__name,
                   ','.join([s.to_json_string() for s in self.__software]),
                   ','.join([h.to_json_string() for h in self.__hardware]),
                   ','.join([t.get_json_string() for t in self.__things])
               )


class FogInfrastructure(object):
    __cloud_nodes: List[Node]
    __fog_nodes: List[Node]
    __communication_links: List[InfrastructureLink]
    __things: List[Thing]

    def __init__(self, cloud_nodes: List[Node] = None,
                 fog_nodes: List[Node] = None,
                 links: List[InfrastructureLink] = None,
                 things: List[Thing] = None):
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

    def to_json_string(self) -> str:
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


class FogApplication(object):
    __components: List[ApplicationComponent]
    __links: List[CommunicationLink]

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

    def __init__(self, components: List[ApplicationComponent] = None,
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
    __infrastructure: FogInfrastructure
    __application: FogApplication

    def __init__(self, infrastructure: FogInfrastructure,
                 application: FogApplication):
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
    def from_dict(d: dict) -> Union[FogTorch, dict]:
        """
        Compose a new instance of a fogtorch obejct starting from a dict, it
        should be tipically used in combination with json formatted file reading
        :param d: the dictionary (e.g. using json.loads(filepath)
        :return: a new FogTorch instanced object
        """
        try:
            return FogTorch(
                infrastructure=FogInfrastructure(
                    cloud_nodes=[
                        Node(
                            name=cn['name'],
                            hardware=HardwareConfiguration(
                                cores=cn['hardware']['cores'],
                                cores_cost=cn['hardware']['cores_cost'],
                                ram=cn['hardware']['ram'],
                                ram_cost=cn['hardware']['ram_cost'],
                                storage=cn['hardware']['storage'],
                                storage_cost=cn['hardware']['storage_cost']
                            ),
                            x=cn['x'],
                            y=cn['y'],
                            software=[
                                InstalledSoftware(
                                    name=s[0],
                                    cost=s[1]
                                ) for s in cn['software']
                            ],
                            vm_types=[
                                (vm[0], vm[1]) for vm in cn['vm_types']
                            ] if 'vm_types' in cn else None
                        ) for cn in d['infrastructure']['nodes']['cloud']
                    ],
                    fog_nodes=[
                        Node(
                            name=fn['name'],
                            hardware=HardwareConfiguration(
                                cores=fn['hardware']['cores'],
                                cores_cost=fn['hardware']['cores_cost'],
                                ram=fn['hardware']['ram'],
                                ram_cost=fn['hardware']['ram_cost'],
                                storage=fn['hardware']['storage'],
                                storage_cost=fn['hardware']['storage_cost']
                            ),
                            x=fn['x'],
                            y=fn['y'],
                            software=[
                                InstalledSoftware(
                                    name=s[0],
                                    cost=s[1]
                                ) for s in fn['software']
                            ]
                        ) for fn in d['infrastructure']['nodes']['fog']
                    ],
                    links=[
                        InfrastructureLink(
                            from_node_name=l['from'],
                            to_node_name=l['to'],
                            download_requirements=[
                                LinkRequirement(
                                    qos_profile=QosProfile(
                                        latency=lr['qos']['latency'],
                                        bandwidth=lr['qos']['bandwidth']
                                    ),
                                    percentage=lr['percentage']
                                ) for lr in l['download']
                            ],
                            upload_requirements=[
                                LinkRequirement(
                                    qos_profile=QosProfile(
                                        latency=lr['qos']['latency'],
                                        bandwidth=lr['qos']['bandwidth']
                                    ),
                                    percentage=lr['percentage']
                                ) for lr in l['upload']
                            ]
                        ) for l in d['infrastructure']['links']
                    ],
                    things=[
                        Thing(
                            name=t['name'],
                            thing_type=t['type'],
                            fog_node=t['fog_node'],
                            cost=t['cost'],
                            x=t['x'],
                            y=t['y']
                        ) for t in d['infrastructure']['things']
                    ]
                ),
                application=FogApplication(
                    components=[
                        ApplicationComponent(
                            name=c['name'],
                            software=[
                                SoftwareRequirement(
                                    name=sr
                                ) for sr in c['software']
                            ],
                            hardware=[
                                HardwareRequirement(
                                    name=hr,
                                    value=c['hardware'][hr]
                                ) for hr in c['hardware']
                            ],
                            things=[
                                ThingRequirement(
                                    name=tr['name'],
                                    qos_profile_from=QosProfile(
                                        latency=tr['qos']['from']['latency'],
                                        bandwidth=tr['qos']['from']['bandwidth']
                                    ),
                                    qos_profile_to=QosProfile(
                                        latency=tr['qos']['to']['latency'],
                                        bandwidth=tr['qos']['to']['bandwidth']
                                    ),
                                    invokes=tr['invokes']
                                ) for tr in c['things']
                            ]
                        ) for c in d['application']['components']
                    ],
                    links=[
                        CommunicationLink(
                            from_node=al['from'],
                            to_node=al['to'],
                            latency=al['latency'],
                            upload_bandwidth=al['up'],
                            download_bandwidth=al['down']
                        ) for al in d['application']['links']
                    ]
                )
            )
        except TypeError:
            return {'code': 501, 'message': 'Not a FogTorch input!'}

    def map_to_zephyrus(self) -> Zephyrus:
        """
        Map a FogTorch instance into a Zephyrus one
        :return: A new Zephyrus instanced object
        """
