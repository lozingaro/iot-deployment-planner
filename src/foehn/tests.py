import json
import unittest

from foehn import FogTorch, Port, FunctionalRequire, ThingLocation, Component, \
    StringValue, QosProfile, HardwareRequire, \
    FunctionalProvide, ConsumableResource, Zephyrus, FogApplication, \
    LinkRequire, \
    NonConsumableResourceRequire, FogInfrastructure, FogComponent, \
    LinkLocation, HardwareProvide, LinkComponent, \
    NonConsumableResourceProvide, FogLocation, ThingComponent, Location, \
    NamedValue, SoftwareRequire

# base_project_path = '/home/spz/Developer/foehn'
base_project_path = '/Users/zingaro/Developer/foehn'
fogtorch_input_path = base_project_path + '/data/fogtorch_input.json'
fogtorch_test_path = base_project_path + '/test/fogtorch_input.json'
zephyrus_input_path = base_project_path + '/data/zephyrus_input.json'
zephyrus_test_path = base_project_path + '/test/zephyrus_input.json'


class TestFogTorch(unittest.TestCase):

    # @unittest.skip
    def test_fogtorch_json(self):
        cloud1 = FogLocation(
            name='cloud1',
            software=[
                NamedValue(name='linux', value=0.0),
                NamedValue(name='php', value=0.0),
                NamedValue(name='mySQL', value=45.0),
                NamedValue(name='python', value=0.0)
            ],
            latitude=52.195097,
            longitude=3.0364791,
            hardware=[
                HardwareProvide(
                    name='cores',
                    value=2,
                    cost=2.0
                ),
                HardwareProvide(
                    name='ram',
                    value=3,
                    cost=3.0
                ),
                HardwareProvide(
                    name='storage',
                    value=10,
                    cost=1.0
                )
            ]
        )
        cloud2 = FogLocation(
            name='cloud2',
            software=[
                NamedValue(name='linux', value=50.0),
                NamedValue(name='php', value=0.0),
                NamedValue(name='mySQL', value=60.0),
                NamedValue(name='java', value=0.0)
            ],
            latitude=44.123896,
            longitude=-122.781555,
            hardware=[
                HardwareProvide(
                    name='cores',
                    value=0,
                    cost=4.0
                ),
                HardwareProvide(
                    name='ram',
                    value=0,
                    cost=6.0
                ),
                HardwareProvide(
                    name='storage',
                    value=0,
                    cost=1.0
                )
            ],
            vm_types=[
                NamedValue(name='tiny', value=7.0),
                NamedValue(name='small', value=25.0),
                NamedValue(name='medium', value=50.0),
                NamedValue(name='large', value=100.0),
                NamedValue(name='xlarge', value=200.0)
            ]
        )
        edge1 = FogLocation(
            name='edge1',
            software=[
                NamedValue(name='linux', value=0.0),
                NamedValue(name='php', value=0.0),
                NamedValue(name='mySQL', value=15.0)
            ],
            latitude=43.740186,
            longitude=10.364619,
            hardware=[
                HardwareProvide(
                    name='cores',
                    value=2,
                    cost=4.0
                ),
                HardwareProvide(
                    name='ram',
                    value=4,
                    cost=5.0
                ),
                HardwareProvide(
                    name='storage',
                    value=32,
                    cost=3.0
                )
            ]
        )
        edge2 = FogLocation(
            name='edge2',
            software=[
                NamedValue(name='linux', value=0.0),
                NamedValue(name='php', value=0.0),
            ],
            latitude=43.7464449,
            longitude=10.4615923,
            hardware=[
                HardwareProvide(
                    name='cores',
                    value=2,
                    cost=0.0
                ),
                HardwareProvide(
                    name='ram',
                    value=4,
                    cost=0.0
                ),
                HardwareProvide(
                    name='storage',
                    value=32,
                    cost=0.0
                )
            ]
        )
        ft = FogTorch(
            fog_infrastructure=FogInfrastructure(
                clouds=[cloud1, cloud2],
                fogs=[edge1, edge2],
                links=[
                    LinkLocation(
                        from_node=FogLocation(name='edge1'),
                        to_node=FogLocation(name='cloud1'),
                        download_requirements=[
                            LinkRequire(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=5.25),
                                percentage=0.98
                            ),
                            LinkRequire(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            LinkRequire(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=2.25),
                                percentage=0.98
                            ),
                            LinkRequire(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    ),
                    LinkLocation(
                        from_node=FogLocation(name='edge1'),
                        to_node=FogLocation(name='cloud2'),
                        download_requirements=[
                            LinkRequire(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=5.25),
                                percentage=0.98
                            ),
                            LinkRequire(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            LinkRequire(
                                qos_profile=QosProfile(latency=40,
                                                       bandwidth=2.25),
                                percentage=0.98
                            ),
                            LinkRequire(
                                qos_profile=QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    )
                ],
                things=[
                    ThingLocation(
                        name='fire_sensor_1',
                        latitude=43.7464449,
                        longitude=10.4615923,
                        fog_node=FogLocation(name='edge1'),
                        cost=0.01
                    ),
                    ThingLocation(
                        name='lights_control_1',
                        latitude=43.7464449,
                        longitude=10.4615923,
                        fog_node=FogLocation(name='edge1'),
                        cost=0.03
                    )
                ]
            ),
            fog_application=FogApplication(
                fog_components=[
                    FogComponent(
                        name='IoTController',
                        softwares_required=[
                            SoftwareRequire(name='linux')
                        ],
                        hardware_required=HardwareRequire(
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
                link_components=[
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
        _ = ft.fogtorch_json()
        # with open(fogtorch_test_path, 'w') as outfile:
        #     json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_from_dict(self):
        with open(fogtorch_input_path, 'r') as infile:
            d = json.loads(infile.read())
            invokes = [invoke for sublist in
                       d['application']['components'] for
                       invoke in sublist['things']]

            # invokes = max([[j['invokes'] for j in i['things'] if
            #            j['name'] == 'fire_sensor_1' ]for i in
            #            d['application']['components']])[0]
            print(invokes)
            ft = FogTorch.from_dict(d)
        assert isinstance(ft, FogTorch)
        j = ft.fogtorch_json()
        # print(j)
        with open(fogtorch_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_to_zephyrus(self):
        with open(fogtorch_input_path, 'r') as infile:
            ft = FogTorch.from_dict(json.loads(infile.read()))
        z = ft.zephyrus()
        j = z.zephyrus_json()
        # print(j)
        with open(zephyrus_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)


class TestZephyrus(unittest.TestCase):

    # @unittest.skip
    def test_zephyrus_json(self):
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
                Port(name='cl2'),
                Port(name='cl3')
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
                Port(name='cl1'),
                Port(name='cl3')
            ]
        )
        z = Zephyrus(
            locations=[location_cl1, location_cl2],
            specifications=[
                StringValue(
                    '(Controller=1 and Collector=1)'),
                StringValue(
                    StringValue.TOTAL_COST),
                StringValue(
                    StringValue.SUM_COMPONENTS)
            ],
            components=[component_cl1, component_cl2],
            options=[
                StringValue(StringValue.NO_SIMMETRY_BREAKING),
                StringValue(StringValue.RUN_ONLY_ZEPHYRUS),
                StringValue(StringValue.SOLVER_LEX_GECODE)
            ],
            bind_preferences=[
                StringValue(StringValue.LOCAL)
            ]
        )
        _ = z.zephyrus_json()
        # print(j)
        # with open(zephyrus_test_path, 'w') as outfile:
        #     json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_from_dict(self):
        with open(zephyrus_input_path, 'r') as infile:
            z = Zephyrus.from_dict(json.loads(infile.read()))
        assert isinstance(z, Zephyrus)
        # print(z.zephyrus_json())


if __name__ == '__main__':
    unittest.main()
