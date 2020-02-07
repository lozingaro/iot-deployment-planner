from __future__ import annotations, print_function

from typing import Union, List

from ... import zephyrus


class LinkComponent(zephyrus.Component):
    __label: str
    __from_latency: Union[int, str]
    __to_latency: Union[int, str]
    __from_bandwidth: float
    __to_bandwidth: float
    __from_node: str
    __to_node: str

    def __init__(self, name: str,
                 from_latency: Union[int, str],
                 to_latency: Union[int, str],
                 from_bandwidth: float,
                 to_bandwidth: float):
        self.__name = name
        self.__from_node = name.strip().split('_')[0]
        self.__to_node = name.strip().split('_')[1]
        self.__from_latency = from_latency
        self.__to_latency = to_latency
        self.__from_bandwidth = from_bandwidth
        self.__to_bandwidth = to_bandwidth
        super().__init__(
            name=name,
            resources=[
                zephyrus.NonConsumableResourceRequire(
                    name='from_latency',
                    value=from_latency
                ),
                zephyrus.NonConsumableResourceRequire(
                    name='to_latency',
                    value=to_latency
                ),
                zephyrus.ConsumableResource(
                    name='from_bandwidth',
                    value=from_bandwidth
                ),
                zephyrus.ConsumableResource(
                    name='to_bandwidth',
                    value=to_bandwidth
                )
            ],
            provides=[
                zephyrus.FunctionalProvide(ports=[zephyrus.Port(name=name)],
                                           num=1)]
        )

    def name(self):
        return self.__name

    def from_latency(self):
        return self.__from_latency

    def to_latency(self):
        return self.__to_latency

    def from_bandwidth(self):
        return self.__from_bandwidth

    def to_bandwith(self):
        return self.__to_bandwidth

    def fogtorch_json(self):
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
                   self.__from_latency,
                   self.__to_bandwidth,
                   self.__from_bandwidth
               )


class ThingComponent(zephyrus.Component):
    __label: str
    __link: LinkComponent
    __invokes: int

    def __init__(self, name: str, link: LinkComponent, invokes: int = 0):
        self.__name = name
        self.__link = link
        self.__invokes = invokes
        super().__init__(
            name=name,
            resources=[
                zephyrus.ConsumableResource(
                    name='invokes',
                    value=invokes
                )
            ],
            provides=[zephyrus.FunctionalProvide(
                ports=[zephyrus.Port(name=self.__name)], num=1)],
            requires=[
                zephyrus.FunctionalRequire(port=zephyrus.Port(name=link.name()),
                                           num=1)]
        )

    def fogtorch_json(self) -> str:
        """"
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '{' \
               '\"name\":\"%s\",' \
               '\"qos\":' \
               '{' \
               '\"to\":' \
               '{' \
               '\"latency\":%d,' \
               '\"bandwidth\":%d' \
               '},' \
               '\"from\":' \
               '{' \
               '\"latency\":%d,' \
               '\"bandwidth\":%d' \
               '}' \
               '},' \
               '\"invokes\":%d' \
               '}' % (
                   self.__name,
                   self.__link.to_latency(),
                   self.__link.to_bandwith(),
                   self.__link.from_latency(),
                   self.__link.from_bandwidth(),
                   self.__invokes
               )

    def components(self) -> List[zephyrus.Component]:
        return [self.__link]


class HardwareRequire(object):
    __vm_type: str
    __cost: float

    def __init__(self, vm_type: str, cost: float):
        self.__vm_type = vm_type
        self.__cost = cost

    def vm_type(self):
        return self.__vm_type

    def cost(self):
        return self.__cost

    def fogtorch_json(self):
        return '\"vm_type\":\"%s\",' \
               '\"cost\":%.1f' % (
                   self.__vm_type,
                   self.__cost
               )


class SoftwareRequire(zephyrus.Port):
    __label: str

    def __init__(self, name: str):
        self.__name = name
        super().__init__(name=name)

    def fogtorch_json(self) -> str:
        return f'\"{self.__name}\"'


class FogComponent(zephyrus.Component):
    __label: str
    __softwares_required: List[SoftwareRequire]
    __hardware_required: HardwareRequire
    __things_required: List[ThingComponent]

    def __init__(
            self,
            name: str,
            hardware_required: HardwareRequire,
            softwares_required: List[SoftwareRequire] = None,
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
                zephyrus.ConsumableResource(
                    name='cores',
                    value=8 if self.__hardware_required.vm_type() == 'xlarge'
                    else 4 if self.__hardware_required.vm_type() == 'large'
                    else 2 if self.__hardware_required.vm_type() == 'medium'
                    else 1
                ),
                zephyrus.ConsumableResource(
                    name='ram',
                    value=16 if self.__hardware_required.vm_type() == 'xlarge'
                    else 8 if self.__hardware_required.vm_type() == 'large'
                    else 4 if self.__hardware_required.vm_type() == 'medium'
                    else 2 if self.__hardware_required.vm_type() == 'small'
                    else 1
                ),
                zephyrus.ConsumableResource(
                    name='storage',
                    value=160 if self.__hardware_required.vm_type() == 'xlarge'
                    else 80 if self.__hardware_required.vm_type() == 'large'
                    else 40 if self.__hardware_required.vm_type() == 'medium'
                    else 20 if self.__hardware_required.vm_type() == 'small'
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
                             port=zephyrus.Port(name=t.name()), num=1)
                         for t in self.__things_required
                     ]
        )

    def fogtorch_json(self) -> str:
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
                       [s.fogtorch_json() for s in self.__softwares_required]),
                   self.__hardware_required.fogtorch_json(),
                   ','.join([t.fogtorch_json() for t in
                             self.__things_required])
               )

    def name(self) -> str:
        return self.__name

    def components(self) -> List[zephyrus.Component]:
        components = []
        for i in self.__things_required:
            components.append(i)
            for j in i.components():
                components.append(j)

        return components


class FogApplication(object):
    __fog_components: List[FogComponent]
    __link_components: List[LinkComponent]

    def __init__(self, fog_components: List[FogComponent] = None,
                 link_components: List[LinkComponent] = None):
        if link_components is None:
            link_components = []
        self.__link_components = link_components
        if fog_components is None:
            fog_components = []
        self.__fog_components = fog_components

    def fogtorch_json(self) -> str:
        """
        Represent this object as a JSON string
        :return: The valid JSON formatted string representation of this object
        """
        return '\"components\":[%s],' \
               '\"links\":[%s]' % (
                   ','.join([c.fogtorch_json() for c in self.__fog_components]),
                   ','.join([l.fogtorch_json() for l in self.__link_components])
               )

    def components(self) -> List[zephyrus.Component]:
        components: List[zephyrus.Component] = []
        for i in self.__fog_components:
            components.append(i)
            for j in i.components():
                components.append(j)
        for i in self.__link_components:
            components.append(i)

        return components

    def fog_components(self) -> List[FogComponent]:
        return self.__fog_components

    def link_components(self) -> List[LinkComponent]:
        return self.__link_components
