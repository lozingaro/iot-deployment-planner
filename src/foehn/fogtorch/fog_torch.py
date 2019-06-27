from __future__ import annotations

from foehn.zephyrus.zephyrus import Port, Zephyrus, Specification, Option, BindPreference

from .fog_infrastructure import FogInfrastructure, CloudNode, \
    HardwareConfiguration, InstalledSoftware, FogNode, InfrastructureLink, \
    LinkRequirement, QosProfile, ThingNode
from .fog_application import FogApplication, ThingComponent, LinkComponent, \
    FogComponentHardwareRequirement, FogComponent

__infrastructure: FogInfrastructure
__application: FogApplication


class FogTorch(object):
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

    def to_zephyrus(self) -> Zephyrus:
        z = Zephyrus(
            specifications=[
                Specification(value="distance"),
                Specification(value=Specification.TOTAL_COST),
                Specification(
                    value=Specification.SUM_COMPONENTS
                )
            ],
            options=[
                Option(Option.RUN_ONLY_ZEPHYRUS),
                Option(Option.SOLVER_LEX_GECODE),
                Option(Option.NO_SIMMETRY_BREAKING)
            ],
            bind_preferences=[
                BindPreference(BindPreference.LOCAL)
            ]
        )
        z.add_specification(
            Specification(value='( %s )' % ' and '.join(
                [f'{i.get_name()} = 1' for i in
                 self.__application.get_fog_components()]))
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
        :return: a new fogtorch instanced object
        """
        return FogTorch(
            infrastructure=FogInfrastructure(
                cloud_nodes=[
                    CloudNode(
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
                    FogNode(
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
                    ThingNode(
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
                            Port(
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
