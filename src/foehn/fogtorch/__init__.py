from __future__ import annotations

from .application import *
from .infrastructure import *

from .. import zephyrus


class NamedValue(object):
    __name: str
    __cost: float

    def __init__(self, name: str, cost: float):
        self.__name = name
        self.__cost = cost

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__name == other.get_name()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__name != other.get_name()

    def get_name(self):
        return self.__name

    def get_cost(self):
        return self.__cost

    def fogtorch_json(self):
        return '[\"%s\",%.1f]' % (self.__name, self.__cost)


class FogTorch(object):
    __fog_infrastructure: FogInfrastructure
    __fog_application: FogApplication

    def __init__(self, fog_infrastructure: FogInfrastructure,
                 fog_application: FogApplication):
        """
        The FogTorch planner takes as input a definition for the fog
        infrastructure and one for the fog application. This class provides a
        object representation of the FogTorchPI model and some methods to
        handle the input for the MonteCarlo search algorithm.
        :param fog_infrastructure: The fog infrastructure following the model
        specified in FogTorchPI
        :param fog_application: The fog application following the model
        specified in FogTorchPI
        """
        self.__fog_infrastructure = fog_infrastructure
        self.__fog_application = fog_application

    def fogtorch_json(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"infrastructure\":{%s},' \
               '\"application\":{%s}' \
               '}' % (
                   self.__fog_infrastructure.fogtorch_json(),
                   self.__fog_application.fogtorch_json()
               )

    def to_zephyrus(self) -> zephyrus.Zephyrus:
        z = zephyrus.Zephyrus(
            specifications=[
                zephyrus.StringValue(value="distance"),
                zephyrus.StringValue(value=zephyrus.StringValue.TOTAL_COST),
                zephyrus.StringValue(
                    value=zephyrus.StringValue.SUM_COMPONENTS
                )
            ],
            options=[
                zephyrus.StringValue(zephyrus.StringValue.RUN_ONLY_ZEPHYRUS),
                zephyrus.StringValue(zephyrus.StringValue.SOLVER_LEX_GECODE),
                zephyrus.StringValue(zephyrus.StringValue.NO_SIMMETRY_BREAKING)
            ],
            bind_preferences=[
                zephyrus.StringValue(zephyrus.StringValue.LOCAL)
            ]
        )
        z.add_specification(
            zephyrus.StringValue(value='( %s )' % ' and '.join(
                [f'{i.get_name()} = 1' for i in
                 self.__fog_application.get_fog_components()]))
        )
        for i in self.__fog_application.get_fog_components():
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
            fog_infrastructure=FogInfrastructure(
                clouds=[
                    CloudLocation(
                        name=cn['name'],
                        hardware=HardwareProvide(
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
                            SoftwareProvide(
                                name=s[0],
                                cost=s[1]
                            ) for s in cn['software']
                        ],
                        vm_types=[
                            (vm[0], vm[1]) for vm in cn['vm_types']
                        ] if 'vm_types' in cn else None
                    ) for cn in d['infrastructure']['nodes']['cloud']
                ],
                fogs=[
                    FogLocation(
                        name=fn['name'],
                        hardware=HardwareProvide(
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
                            SoftwareProvide(
                                name=s[0],
                                cost=s[1]
                            ) for s in fn['software']
                        ]
                    ) for fn in d['infrastructure']['nodes']['fog']
                ],
                links=[
                    LinkLocation(
                        from_node_name=l['from'],
                        to_node_name=l['to'],
                        download_requirements=[
                            LinkRequire(
                                qos_profile=QosProfile(
                                    latency=lr['qos']['latency'],
                                    bandwidth=lr['qos']['bandwidth']
                                ),
                                percentage=lr['percentage']
                            ) for lr in l['download']
                        ],
                        upload_requirements=[
                            LinkRequire(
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
                    ThingLocation(
                        name=t['name'],
                        thing_type=t['type'],
                        fog_node=t['fog_node'],
                        cost=t['cost'],
                        x=t['x'],
                        y=t['y']
                    ) for t in d['infrastructure']['things']
                ]
            ),
            fog_application=FogApplication(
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
