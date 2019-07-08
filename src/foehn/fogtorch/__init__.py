from __future__ import annotations

from typing import Dict

from .application import *
from .infrastructure import *
from .. import zephyrus

VM_TYPES: Dict[str, Dict[str, int]] = {
    'xlarge': {
        'cores': 8,
        'ram': 16,
        'storage': 160
    },
    'large': {
        'cores': 4,
        'ram': 8,
        'storage': 80
    },
    'medium': {
        'cores': 2,
        'ram': 4,
        'storage': 40
    },
    'small': {
        'cores': 1,
        'ram': 2,
        'storage': 20
    },
    'tiny': {
        'cores': 1,
        'ram': 1,
        'storage': 10
    },
}


class NamedValue(object):
    __label: str
    __value: float  # TODO generlize values to no-float types

    def __init__(self, name: str, value: float):
        self.__label = '_'.join(name.strip().split()).lower()
        self.__value = value

    def __eq__(self, other) -> bool:
        """
        Override the default Equals behavior
        :param other: The object to compare
        :return: True if the two objects are considered equal, False otherwise
        """
        if isinstance(other, self.__class__):
            return self.__label == other.label()
        return False

    def __ne__(self, other) -> bool:
        """
        Override the default Unequal behavior
        :param other: The object to compare
        :return: True if the two objects are considered non-equal, False
        otherwise
        """
        return self.__label != other.label()

    def label(self):
        return self.__label

    def value(self):
        return self.__value

    def fogtorch_json(self):
        return '[\"%s\",%.1f]' % (self.__label, self.__value)


fog_nodes: List[FogLocation] = []


def fogs_builder(fogs_list: list) -> List[FogLocation]:
    """

    :param fogs_list:
    :return:
    """
    fogs = [
        FogLocation(
            name=fn['name'],
            hardware=[
                HardwareProvide(
                    name='cores',
                    value=fn['hardware']['cores'],
                    cost=fn['hardware']['cores_cost']
                ),
                HardwareProvide(
                    name='ram',
                    value=fn['hardware']['ram'],
                    cost=fn['hardware']['ram_cost']
                ),
                HardwareProvide(
                    name='storage',
                    value=fn['hardware']['storage'],
                    cost=fn['hardware']['storage_cost']
                )
            ],
            latitude=fn['x'],
            longitude=fn['y'],
            software=[
                NamedValue(
                    name=s[0],
                    value=s[1]
                ) for s in fn['software']
            ]
        ) for fn in fogs_list
    ]
    for i in fogs:
        fog_nodes.append(i)

    return fog_nodes


cloud_nodes: List[FogLocation] = []


def clouds_builder(clouds_list: list) -> List[FogLocation]:
    clouds = [FogLocation(
        name=cn['name'],
        hardware=[
            HardwareProvide(
                name='cores',
                value=cn['hardware']['cores'],
                cost=cn['hardware']['cores_cost']
            ),
            HardwareProvide(
                name='ram',
                value=cn['hardware']['ram'],
                cost=cn['hardware']['ram_cost']
            ),
            HardwareProvide(
                name='storage',
                value=cn['hardware']['storage'],
                cost=cn['hardware']['storage_cost']
            )
        ],
        latitude=cn['x'],
        longitude=cn['y'],
        software=[
            NamedValue(name=s[0], value=s[1])
            for s in cn['software']
        ],
        vm_types=[
            NamedValue(vm[0], vm[1]) for vm in cn['vm_types']
        ] if 'vm_types' in cn else None
    ) for cn in clouds_list
    ]
    for i in clouds:
        cloud_nodes.append(i)

    return cloud_nodes


def node(name: str) -> FogLocation:
    for f in fog_nodes + cloud_nodes:
        if f.name() == name:
            return f
    return FogLocation(name=name)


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

    def zephyrus(self) -> zephyrus.Zephyrus:
        z = zephyrus.Zephyrus(
            options=[
                zephyrus.StringValue(
                    zephyrus.StringValue.OPT_RUN_ONLY_ZEPHYRUS),
                zephyrus.StringValue(
                    zephyrus.StringValue.OPT_SOLVER_LEX_GECODE),
                zephyrus.StringValue(
                    zephyrus.StringValue.OPT_NO_SIMMETRY_BREAKING)
            ],
            bind_preferences=[
                zephyrus.StringValue(zephyrus.StringValue.PREF_LOCAL)
            ]
        )
        # TODO remove distance and percentages from link locations resources
        # TODO insert distance and percentages as specifications instead
        # specifications:
        #   1. components deployment constraints
        z.add_specification(zephyrus.StringValue(value='( %s )' % ' and '.join(
            [f'{i.name()} = 1' for i in
             self.__fog_application.fog_components()])))
        #   2. function to be minimized
        #       2.1. the built in cost
        z.add_specification(
            zephyrus.StringValue(value=zephyrus.StringValue.SPEC_TOTAL_COST))
        #       2.2. for every link component deployed in a link
        #       location minimize the distance of the link
        #       2.3. for every link component deployed in a link
        #       location minimize the qos profile download percentage
        #       2.4. for every link component deployed in a link
        #       location minimize the qos profile upload percentage
        for i in self.__fog_application.link_components():
            location_name = ''
            distance = ''
            from_percentage = ''
            to_percentage = ''
            z.add_specification(zephyrus.StringValue(
                value="{i.name()}[0].{location_name} * {distance}")),
            z.add_specification(zephyrus.StringValue(
                value="{i.name()}[0].{location_name} * {from_percentage}")),
            z.add_specification(zephyrus.StringValue(
                value="{i.name()}[0].{location_name} * {to_percentage}")),
        # components
        #   from fog application
        for i in self.__fog_application.components():
            z.add_component(i)
        #   from fog infrastructure
        for i in self.__fog_infrastructure.components():
            z.add_component(i)
        # locations
        #   from fog infrastructure
        for i in self.__fog_infrastructure.locations():
            z.add_location(i)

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
                clouds=clouds_builder(
                    clouds_list=d['infrastructure']['nodes']['cloud']
                ),
                fogs=fogs_builder(
                    fogs_list=d['infrastructure']['nodes']['fog']
                ),
                links=[
                    LinkLocation(
                        from_node=node(name=l['from']),
                        to_node=node(name=l['to']),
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
                        fog_node=node(name=t['fog_node']),
                        cost=t['cost'],
                        latitude=t['x'],
                        longitude=t['y'],
                        invokes=max(
                            [0] +
                            [j['invokes'] for i in
                             d['application']['components']
                             for j in i['things'] if
                             j['name'] == t['name']]
                        )
                    ) for t in d['infrastructure']['things']
                ]
            ),
            fog_application=FogApplication(
                fog_components=[
                    FogComponent(
                        name=c['name'],
                        softwares_required=[
                            SoftwareRequire(name=sr) for sr in c['software']
                        ],
                        hardware_required=HardwareRequire(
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
                link_components=[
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
