from __future__ import annotations

from typing import List, Union, Tuple

import zephyrus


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


class CloudPort(zephyrus.Port):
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


class FogPort(zephyrus.Port):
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
    __cloud_nodes: List[CloudPort]
    __fog_nodes: List[FogPort]
    __communication_links: List[InfrastructureLink]
    __things: List[Thing]

    def __init__(self, cloud_nodes: List[zephyrus.Port] = None,
                 fog_nodes: List[zephyrus.Port] = None,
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


class LinkComponent(zephyrus.Component):
    __port: zephyrus.Port
    __resources: List[Union[zephyrus.ConsumableResourceRequire,
                            zephyrus.NonConsumableResourceRequire]]
    __to_latency: Union[int, str]
    __to_bandwidth: float
    __from_bandwidth: float
    __from_node: str
    __to_node: str

    def __init__(self, name: str,
                 to_latency: Union[int, str],
                 from_latency: Union[int, str],
                 to_bandwidth: float,
                 from_bandwidth: float):
        self.__from_node = name.strip().split('_')[0]
        self.__to_node = name.strip().split('_')[1]
        self.__from_bandwidth = from_bandwidth
        self.__to_bandwidth = to_bandwidth
        self.__to_latency = to_latency
        self.__port = zephyrus.Port(name=name)
        self.__resources = [
            zephyrus.NonConsumableResourceRequire(
                name='to_latency',
                value=to_latency
            ),
            zephyrus.ConsumableResourceRequire(
                name='to_bandwidth',
                value=to_bandwidth
            ),
            zephyrus.NonConsumableResourceRequire(
                name='from_latency',
                value=from_latency
            ),
            zephyrus.ConsumableResourceRequire(
                name='from_bandwidth',
                value=from_bandwidth
            )
        ]
        super().__init__(
            name=name,
            resources=self.__resources,
            provides=[zephyrus.FunctionalProvide(ports=[self.__port], num=1)],
            requires=[]
        )

    def get_port(self):
        return self.__port

    def get_resources(self):
        return self.__resources

    def to_fogtorch_json_string(self):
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
                   self.__to_latency,
                   self.__to_bandwidth,
                   self.__from_bandwidth
               )


class ThingComponent(zephyrus.Component):
    __name: str
    __link: LinkComponent
    __resources: List[zephyrus.ConsumableResourceRequire]
    __port: zephyrus.Port

    def __init__(self, name: str, link: LinkComponent, invokes: int = 0):
        self.__name = name
        self.__link = link
        self.__resources = [
            zephyrus.ConsumableResourceRequire(
                name='invokes',
                value=invokes
            )
        ]
        self.__port = zephyrus.Port(name=self.__name)
        super().__init__(
            name=name,
            resources=self.__resources,
            provides=[zephyrus.FunctionalProvide(ports=[self.__port], num=1)],
            requires=[
                zephyrus.FunctionalRequire(port=self.__link.get_port(), num=1)]
        )

    def get_fogtorch_json_string(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"name\":\"%s\",' \
               '\"qos\":{\"to\":{' \
               '\"latency\":%d,' \
               '\"bandwidth\":%d' \
               '},\"from\":{' \
               '\"latency\":%d,' \
               '\"bandwidth\":%d' \
               '}},' \
               '\"invokes\":%d' \
               '}' % (
                   self.__name,
                   self.__link.get_resources()[0].get_value(),
                   self.__link.get_resources()[1].get_value(),
                   self.__link.get_resources()[2].get_value(),
                   self.__link.get_resources()[3].get_value(),
                   self.__resources[0].get_value()
               )

    def get_link(self) -> LinkComponent:
        return self.__link


class FogComponentHardwareRequirement(object):
    __vm_type: str
    __cost: float

    def __init__(self, vm_type: str, cost: float):
        self.__vm_type = vm_type
        self.__cost = cost

    def get_vm_type(self):
        return self.__vm_type

    def get_cost(self):
        return self.__cost

    def to_fogtorch_json_string(self):
        return '\"vm_type\":\"%s\",' \
               '\"cost\":%.1f' % (
                   self.__vm_type,
                   self.__cost
               )


class FogSoftwareComponent(zephyrus.Port):
    pass


class FogComponent(zephyrus.Component):
    __name: str
    __softwares_required: List[FogSoftwareComponent]
    __hardware_required: FogComponentHardwareRequirement
    __things_required: List[ThingComponent]

    def __init__(
            self,
            name: str,
            hardware_required: FogComponentHardwareRequirement,
            softwares_required: List[zephyrus.Port] = None,
            things_required: List[ThingComponent] = None
    ):
        """
        Specification of a component with specific functional (ports) and 
        non-functional (consumable and non-consumable) requirements. 
        In addition to a component, a fog component is connected to a set of 
        things (component themselves).
        :param name: The name of this component, unique identifier for it
        :param softwares_required: The software (functional requirements) 
        required by this component to run, provided as additional ports' names
        :param hardware_required:  
        :param things_required: 
        """
        self.__name = name
        self.__hardware_required = hardware_required
        if softwares_required is None:
            softwares_required = []
        self.__softwares_required = softwares_required
        if things_required is None:
            things_required = []
        self.__things_required = things_required
        super().__init__(
            name=name,
            resources=[
                zephyrus.ConsumableResourceRequire(
                    name='vCPUs',
                    value=8 if hardware_required.get_vm_type() == 'xlarge'
                    else 4 if hardware_required.get_vm_type() == 'large'
                    else 2 if hardware_required.get_vm_type() == 'medium'
                    else 1
                ),
                zephyrus.ConsumableResourceRequire(
                    name='RAM',
                    value=16 if hardware_required.get_vm_type() == 'xlarge'
                    else 8 if hardware_required.get_vm_type() == 'large'
                    else 4 if hardware_required.get_vm_type() == 'medium'
                    else 2 if hardware_required.get_vm_type() == 'small'
                    else 1
                ),
                zephyrus.ConsumableResourceRequire(
                    name='HDD',
                    value=160 if hardware_required.get_vm_type() == 'xlarge'
                    else 80 if hardware_required.get_vm_type() == 'large'
                    else 40 if hardware_required.get_vm_type() == 'medium'
                    else 20 if hardware_required.get_vm_type() == 'small'
                    else 10
                )
            ],
            provides=[zephyrus.FunctionalProvide(
                ports=[zephyrus.Port(name=self.__name)], num=1)],
            requires=[
                         zephyrus.FunctionalRequire(port=s, num=1) for s in
                         self.__softwares_required
                     ] + [
                         zephyrus.FunctionalRequire(
                             port=zephyrus.Port(name=t.get_name()), num=1)
                         for t in self.__things_required
                     ],
            conflicts=[]
        )

    def to_fogtorch_json_string(self) -> str:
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
                   ','.join(
                       [s.to_json_string() for s in self.__softwares_required]),
                   self.__hardware_required.to_fogtorch_json_string(),
                   ','.join([t.get_fogtorch_json_string() for t in
                             self.__things_required])
               )

    def get_things(self) -> List[ThingComponent]:
        return self.__things_required


class FogApplication(object):
    __components: List[FogComponent]
    __links: List[LinkComponent]

    def __init__(self, components: List[FogComponent] = None,
                 links: List[LinkComponent] = None):
        if links is None:
            links = []
        self.__links = links
        if components is None:
            components = []
        self.__components = components

    def to_fogtorch_json_string(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"components\":[%s],' \
               '\"links\":[%s]' % (
                   ','.join([c.to_fogtorch_json_string() for c in
                             self.__components]),
                   ','.join([l.to_fogtorch_json_string() for l in self.__links])
               )

    def get_links(self) -> List[LinkComponent]:
        return self.__links

    def get_fog_components(self) -> List[FogComponent]:
        return self.__components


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
               '}' % (
                   self.__infrastructure.to_fogtorch_json_string(),
                   self.__application.to_fogtorch_json_string()
               )

    def to_zephyrus(self) -> zephyrus.Zephyrus:
        z = zephyrus.Zephyrus(
            specifications=[
                zephyrus.Specification(zephyrus.Specification.TOTAL_COST),
                zephyrus.Specification(zephyrus.Specification.SUM_COMPONENTS)
            ],
            options=[
                zephyrus.Option(zephyrus.Option.RUN_ONLY_ZEPHYRUS),
                zephyrus.Option(zephyrus.Option.SOLVER_LEX_GECODE),
                zephyrus.Option(zephyrus.Option.NO_SIMMETRY_BREAKING)
            ],
            bind_preferences=[
                zephyrus.BindPreference(zephyrus.BindPreference.LOCAL)
            ]
        )
        for i in self.__application.get_fog_components():
            z.add_component(i)
            for j in i.get_things():
                z.add_component(j)
                z.add_component(j.get_link())

        return z

    @staticmethod
    def from_dict(d: dict) -> FogTorch:
        """
        Compose a new instance of a fogtorch obejct starting from a dict, it
        should be tipically used in combination with json formatted file reading
        :param d: the dictionary (e.g. using json.loads(filepath)
        :return: a new FogTorch instanced object
        """
        return FogTorch(
            infrastructure=FogInfrastructure(
                cloud_nodes=[
                    CloudPort(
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
                    FogPort(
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
                    FogComponent(
                        name=c['name'],
                        softwares_required=[
                            zephyrus.Port(
                                name=sr
                            ) for sr in c['software']
                        ],
                        hardware_required=FogComponentHardwareRequirement(
                            vm_type=c['hardware']['vm_type'],
                            cost=c['hardware']['cost']
                        ),
                        things_required=[
                            ThingComponent(
                                name=tc['name'],
                                link=LinkComponent(
                                    name=f"{c['name']}_{tc['name']}_link",
                                    to_latency=tc['qos']['to']['latency'],
                                    from_latency=tc['qos']['from']['latency'],
                                    to_bandwidth=tc['qos']['to']['bandwidth'],
                                    from_bandwidth=tc['qos']['from'][
                                        'bandwidth']
                                ),
                                invokes=tc['invokes']
                            ) for tc in c['things']
                        ]
                    ) for c in d['application']['components']
                ],
                links=[
                    LinkComponent(
                        name=f"{lc['from']}_{lc['to']}_link",
                        to_latency=lc['latency'],
                        from_latency=lc['latency'],
                        to_bandwidth=lc['up'],
                        from_bandwidth=lc['down']
                    ) for lc in d['application']['links']
                ]
            )
        )
