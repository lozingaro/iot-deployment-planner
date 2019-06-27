from foehn.zephyrus import zephyrus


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