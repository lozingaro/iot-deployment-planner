import json
import unittest

from foehn import CloudNode, FogNode, InstalledSoftware, HardwareConfiguration, \
    FogTorch, FogInfrastructure, InfrastructureLink, QosProfile, \
    LinkRequirement, LinkComponent, ThingNode, FogApplication, FogComponent, \
    FogComponentHardwareRequirement, ThingComponent
from foehn.zephyrus.zephyrus import Port, FunctionalProvide, ConsumableResource, Zephyrus, \
    Specification, FunctionalRequire, NonConsumableResourceRequire, Conflict, \
    NonConsumableResourceProvide, Option, Component, BindPreference, Location

base_project_path = '/home/spz/Developer/foehn'
# base_project_path = '/Users/zingaro/Developer/python/foehn'
fogtorch_input_path = base_project_path + '/data/fogtorch_input.json'
fogtorch_test_path = base_project_path + '/test/fogtorch_input.json'
zephyrus_input_path = base_project_path + '/data/zephyrus_input.json'
zephyrus_test_path = base_project_path + '/test/zephyrus_input.json'


class TestFogTorch(unittest.TestCase):

    # @unittest.skip
    def test_to_json_string(self):
        cloud1 = CloudNode(
            name='cloud1',
            software=[
                InstalledSoftware(name='linux', cost=0.0),
                InstalledSoftware(name='php', cost=0.0),
                InstalledSoftware(name='mySQL', cost=45.0),
                InstalledSoftware(name='python', cost=0.0)
            ],
            x=52.195097,
            y=3.0364791,
            hardware=HardwareConfiguration(
                cores=0,
                cores_cost=2.0,
                ram=0,
                ram_cost=3.0,
                storage=0,
                storage_cost=1.0
            )
        )
        cloud2 = CloudNode(
            name='cloud2',
            software=[
                InstalledSoftware(name='linux', cost=50.0),
                InstalledSoftware(name='php', cost=0.0),
                InstalledSoftware(name='mySQL', cost=60.0),
                InstalledSoftware(name='java', cost=0.0)
            ],
            x=44.123896,
            y=-122.781555,
            hardware=HardwareConfiguration(
                cores=0,
                cores_cost=4.0,
                ram=0,
                ram_cost=6.0,
                storage=0,
                storage_cost=1.0
            ),
            vm_types=[
                ('tiny', 7.0),
                ('small', 25.0),
                ('medium', 50.0),
                ('large', 100.0),
                ('xlarge', 200.0)
            ]
        )
        edge1 = FogNode(
            name='edge1',
            software=[
                InstalledSoftware(name='linux', cost=0.0),
                InstalledSoftware(name='php', cost=0.0),
                InstalledSoftware(name='mySQL', cost=15.0)
            ],
            x=43.740186,
            y=10.364619,
            hardware=HardwareConfiguration(
                cores=2,
                cores_cost=4.0,
                ram=4,
                ram_cost=5.0,
                storage=32,
                storage_cost=3.0
            )
        )
        edge2 = FogNode(
            name='edge2',
            software=[
                InstalledSoftware(name='linux', cost=0.0),
                InstalledSoftware(name='php', cost=0.0),
            ],
            x=43.7464449,
            y=10.4615923,
            hardware=HardwareConfiguration(
                cores=2,
                cores_cost=0.0,
                ram=4,
                ram_cost=0.0,
                storage=32,
                storage_cost=0.0
            )
        )
        ft = FogTorch(
            infrastructure=FogInfrastructure(
                cloud_nodes=[cloud1, cloud2],
                fog_nodes=[edge1, edge2],
                links=[
                    InfrastructureLink(
                        from_node_name='edge1',
                        to_node_name='cloud1',
                        download_requirements=[
                            LinkRequirement(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=5.25),
                                percentage=0.98
                            ),
                            LinkRequirement(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            LinkRequirement(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=2.25),
                                percentage=0.98
                            ),
                            LinkRequirement(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    ),
                    InfrastructureLink(
                        from_node_name='edge1',
                        to_node_name='cloud2',
                        download_requirements=[
                            LinkRequirement(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=5.25),
                                percentage=0.98
                            ),
                            LinkRequirement(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            LinkRequirement(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=2.25),
                                percentage=0.98
                            ),
                            LinkRequirement(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    )
                ],
                things=[
                    ThingNode(
                        name='fire_sensor_1',
                        thing_type='fire',
                        x=43.7464449,
                        y=10.4615923,
                        fog_node='edge1',
                        cost=0.01
                    ),
                    ThingNode(
                        name='lights_control_1',
                        thing_type='lights_control',
                        x=43.7464449,
                        y=10.4615923,
                        fog_node='edge1',
                        cost=0.03
                    )
                ]
            ),
            application=FogApplication(
                components=[
                    FogComponent(
                        name='IoTController',
                        softwares_required=[
                            Port(name='linux')
                        ],
                        hardware_required=
                        FogComponentHardwareRequirement(
                            vm_type='tiny',
                            cost=0.0
                        ),
                        things_required=[
                            ThingComponent(
                                name='fire_sensor_1',
                                link=LinkComponent(
                                    name='fire_sensor_1_link',
                                    to_latency=100,
                                    to_bandwidth=0.1,
                                    from_latency=100,
                                    from_bandwidth=0.5
                                ),
                                invokes=43200
                            ),
                            ThingComponent(
                                name='lights_control_1',
                                link=LinkComponent(
                                    name='lights_control_1_link',
                                    to_latency=200,
                                    to_bandwidth=0.9,
                                    from_latency=200,
                                    from_bandwidth=1.0
                                ),
                                invokes=2160
                            )
                        ]
                    )
                ],
                links=[
                    LinkComponent(
                        name='IoTController_DataStorage_link',
                        to_latency=160,
                        from_latency=160,
                        to_bandwidth=3.5,
                        from_bandwidth=0.5
                    ),
                    LinkComponent(
                        name='IoTController_Dashboard_link',
                        to_latency=140,
                        from_latency=140,
                        to_bandwidth=0.9,
                        from_bandwidth=0.4
                    )
                ]
            )
        )
        _ = ft.to_json_string()
        # with open(fogtorch_test_path, 'w') as outfile:
        #     json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_from_dict(self):
        with open(fogtorch_input_path, 'r') as infile:
            ft = FogTorch.from_dict(json.loads(infile.read()))
        assert isinstance(ft, FogTorch)
        j = ft.to_json_string()
        # print(j)
        with open(fogtorch_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_to_zephyrus(self):
        with open(fogtorch_input_path, 'r') as infile:
            ft = FogTorch.from_dict(json.loads(infile.read()))
        z = ft.to_zephyrus()
        j = z.to_json_string()
        # print(j)
        with open(zephyrus_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)


class TestZephyrus(unittest.TestCase):

    # @unittest.skip
    def test_to_json_string(self):
        location_cl1 = Location(
            name='LOC_CL1', number=1,
            resources=[
                NonConsumableResourceProvide(
                    name='LT',
                    values=['high'],
                    number=10
                ),
                ConsumableResource(name='DDTR', value=100)
            ],
            cost=0
        )
        location_cl2 = Location(
            name='LOC_CL2', number=1,
            resources=[
                NonConsumableResourceProvide(
                    name='LT',
                    values=['medium', 'high'],
                    number=10
                ),
                ConsumableResource(name='DDTR', value=100)
            ],
            cost=0
        )
        component_cl1 = Component(
            name='CL1',
            resources=[
                NonConsumableResourceRequire(name='LT', value='high'),
                ConsumableResource(name='DDTR', value=100)
            ],
            provides=[
                FunctionalProvide(ports=[
                    Port('cl1_a'),
                    Port('cl1_b')
                ]),
                FunctionalProvide(
                    ports=[
                        Port('cl1_c'),
                        Port('cl1_d')
                    ]),
            ],
            requires=[FunctionalRequire(Port(name='storage'),
                                        num=1),
                      FunctionalRequire(
                          Port(name='controller'), num=1)],
            conflicts=[
                Conflict(port=Port(name='cl2')),
                Conflict(port=Port(name='cl3'))
            ]
        )
        component_cl2 = Component(
            name='CL2',
            resources=[
                NonConsumableResourceRequire(name='LT',
                                             value='medium'),
                ConsumableResource(name='DDTR', value=100)
            ],
            provides=[
                FunctionalProvide(ports=[
                    Port('cl2_a'),
                    Port('cl2_b')
                ]),
                FunctionalProvide(ports=[
                    Port('cl2_c'),
                    Port('cl2_d')
                ]),
            ],
            requires=[
                FunctionalRequire(
                    Port(name='storage'), num=1),
                FunctionalRequire(
                    Port(name='controller'), num=1)],
            conflicts=[
                Conflict(port=Port(name='cl1')),
                Conflict(port=Port(name='cl3'))
            ]
        )
        z = Zephyrus(
            locations=[location_cl1, location_cl2],
            specifications=[
                Specification(
                    '(Controller=1 and Collector=1)'),
                Specification(
                    Specification.TOTAL_COST),
                Specification(
                    Specification.SUM_COMPONENTS)
            ],
            components=[component_cl1, component_cl2],
            options=[
                Option(Option.NO_SIMMETRY_BREAKING),
                Option(Option.RUN_ONLY_ZEPHYRUS),
                Option(Option.SOLVER_LEX_GECODE)
            ],
            bind_preferences=[
                BindPreference(BindPreference.LOCAL)
            ]
        )
        _ = z.to_json_string()
        # print(j)
        # with open(zephyrus_test_path, 'w') as outfile:
        #     json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_from_dict(self):
        with open(zephyrus_input_path, 'r') as infile:
            z = Zephyrus.from_dict(json.loads(infile.read()))
        assert isinstance(z, Zephyrus)
        # print(z.to_json_string())


if __name__ == '__main__':
    unittest.main()
