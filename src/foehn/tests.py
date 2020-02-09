import json
import unittest

import src.foehn as f

base_project_path = '/home/stefanopio.zingaro/Developer/iot-deployment-planner'
# base_project_path = '/Users/zingaro/SD128/Developer/iot-deployment-planner'
fogtorch_input_path = base_project_path + '/data/fogtorch.json'
fogtorch_test_path = base_project_path + '/test/fogtorch.json'
zephyrus_input_path = base_project_path + '/data/zephyrus.json'
zephyrus_test_path = base_project_path + '/test/zephyrus.json'


class TestFogTorch(unittest.TestCase):

    # @unittest.skip
    def test_fogtorch_json(self):
        cloud1 = f.FogLocation(
            name='cloud1',
            software=[
                f.NamedValue(name='linux', value=0.0),
                f.NamedValue(name='php', value=0.0),
                f.NamedValue(name='mySQL', value=45.0),
                f.NamedValue(name='python', value=0.0)
            ],
            latitude=52.195097,
            longitude=3.0364791,
            hardware=[
                f.HardwareProvide(
                    name='cores',
                    value=2,
                    cost=2.0
                ),
                f.HardwareProvide(
                    name='ram',
                    value=3,
                    cost=3.0
                ),
                f.HardwareProvide(
                    name='storage',
                    value=10,
                    cost=1.0
                )
            ]
        )
        cloud2 = f.FogLocation(
            name='cloud2',
            software=[
                f.NamedValue(name='linux', value=50.0),
                f.NamedValue(name='php', value=0.0),
                f.NamedValue(name='mySQL', value=60.0),
                f.NamedValue(name='java', value=0.0)
            ],
            latitude=44.123896,
            longitude=-122.781555,
            hardware=[
                f.HardwareProvide(
                    name='cores',
                    value=0,
                    cost=4.0
                ),
                f.HardwareProvide(
                    name='ram',
                    value=0,
                    cost=6.0
                ),
                f.HardwareProvide(
                    name='storage',
                    value=0,
                    cost=1.0
                )
            ],
            vm_types=[
                f.NamedValue(name='tiny', value=7.0),
                f.NamedValue(name='small', value=25.0),
                f.NamedValue(name='medium', value=50.0),
                f.NamedValue(name='large', value=100.0),
                f.NamedValue(name='xlarge', value=200.0)
            ]
        )
        edge1 = f.FogLocation(
            name='edge1',
            software=[
                f.NamedValue(name='linux', value=0.0),
                f.NamedValue(name='php', value=0.0),
                f.NamedValue(name='mySQL', value=15.0)
            ],
            latitude=43.740186,
            longitude=10.364619,
            hardware=[
                f.HardwareProvide(
                    name='cores',
                    value=2,
                    cost=4.0
                ),
                f.HardwareProvide(
                    name='ram',
                    value=4,
                    cost=5.0
                ),
                f.HardwareProvide(
                    name='storage',
                    value=32,
                    cost=3.0
                )
            ]
        )
        edge2 = f.FogLocation(
            name='edge2',
            software=[
                f.NamedValue(name='linux', value=0.0),
                f.NamedValue(name='php', value=0.0),
            ],
            latitude=43.7464449,
            longitude=10.4615923,
            hardware=[
                f.HardwareProvide(
                    name='cores',
                    value=2,
                    cost=0.0
                ),
                f.HardwareProvide(
                    name='ram',
                    value=4,
                    cost=0.0
                ),
                f.HardwareProvide(
                    name='storage',
                    value=32,
                    cost=0.0
                )
            ]
        )
        ft = f.FogTorch(
            fog_infrastructure=f.FogInfrastructure(
                clouds=[cloud1, cloud2],
                fogs=[edge1, edge2],
                links=[
                    f.LinkLocation(
                        from_node=f.FogLocation(name='edge1'),
                        to_node=f.FogLocation(name='cloud1'),
                        download_requirements=[
                            f.LinkRequire(
                                qos_profile=f.QosProfile(latency=40,
                                                         bandwidth=5.25),
                                percentage=0.98
                            ),
                            f.LinkRequire(
                                qos_profile=f.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            f.LinkRequire(
                                qos_profile=f.QosProfile(latency=40,
                                                         bandwidth=2.25),
                                percentage=0.98
                            ),
                            f.LinkRequire(
                                qos_profile=f.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    ),
                    f.LinkLocation(
                        from_node=f.FogLocation(name='edge1'),
                        to_node=f.FogLocation(name='cloud2'),
                        download_requirements=[
                            f.LinkRequire(
                                qos_profile=f.QosProfile(latency=40,
                                                         bandwidth=5.25),
                                percentage=0.98
                            ),
                            f.LinkRequire(
                                qos_profile=f.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            f.LinkRequire(
                                qos_profile=f.QosProfile(latency=40,
                                                         bandwidth=2.25),
                                percentage=0.98
                            ),
                            f.LinkRequire(
                                qos_profile=f.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    )
                ],
                things=[
                    f.ThingLocation(
                        name='fire_sensor_1',
                        latitude=43.7464449,
                        longitude=10.4615923,
                        fog_node=f.FogLocation(name='edge1'),
                        cost=0.01
                    ),
                    f.ThingLocation(
                        name='lights_control_1',
                        latitude=43.7464449,
                        longitude=10.4615923,
                        fog_node=f.FogLocation(name='edge1'),
                        cost=0.03
                    )
                ]
            ),
            fog_application=f.FogApplication(
                fog_components=[
                    f.FogComponent(
                        name='IoTController',
                        softwares_required=[
                            f.SoftwareRequire(name='linux')
                        ],
                        hardware_required=f.HardwareRequire(
                            vm_type='tiny',
                            cost=0.0
                        ),
                        things_required=[
                            f.ThingComponent(
                                name='fire_sensor_1',
                                link=f.LinkComponent(
                                    name='fire_sensor_1_link',
                                    to_latency=100,
                                    to_bandwidth=0.1,
                                    from_latency=100,
                                    from_bandwidth=0.5
                                ),
                                invokes=43200
                            ),
                            f.ThingComponent(
                                name='lights_control_1',
                                link=f.LinkComponent(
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
                    f.LinkComponent(
                        name='IoTController_DataStorage_link',
                        to_latency=160,
                        from_latency=160,
                        to_bandwidth=3.5,
                        from_bandwidth=0.5
                    ),
                    f.LinkComponent(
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
            ft = f.FogTorch.from_dict(d)
        assert isinstance(ft, f.FogTorch)
        j = ft.fogtorch_json()
        # print(j)
        with open(fogtorch_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_to_zephyrus(self):
        with open(fogtorch_input_path, 'r') as infile:
            ft = f.FogTorch.from_dict(json.loads(infile.read()))
        z = ft.zephyrus()
        j = z.zephyrus_json()
        # print(j)
        with open(zephyrus_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)


class TestZephyrus(unittest.TestCase):

    # @unittest.skip
    def test_zephyrus_json(self):
        location_cl1 = f.Location(
            name='LOC_CL1', number=1,
            resources=[
                f.NonConsumableResourceProvide(
                    name='LT',
                    values=['high'],
                    number=10
                ),
                f.ConsumableResource(name='DDTR', value=100)
            ],
            cost=0
        )
        location_cl2 = f.Location(
            name='LOC_CL2', number=1,
            resources=[
                f.NonConsumableResourceProvide(
                    name='LT',
                    values=['medium', 'high'],
                    number=10
                ),
                f.ConsumableResource(name='DDTR', value=100)
            ],
            cost=0
        )
        component_cl1 = f.Component(
            name='CL1',
            resources=[
                f.NonConsumableResourceRequire(name='LT', value='high'),
                f.ConsumableResource(name='DDTR', value=100)
            ],
            provides=[
                f.FunctionalProvide(ports=[
                    f.Port('cl1_a'),
                    f.Port('cl1_b')
                ]),
                f.FunctionalProvide(
                    ports=[
                        f.Port('cl1_c'),
                        f.Port('cl1_d')
                    ]),
            ],
            requires=[f.FunctionalRequire(f.Port(name='storage'),
                                          num=1),
                      f.FunctionalRequire(
                          f.Port(name='controller'), num=1)],
            conflicts=[
                f.Port(name='cl2'),
                f.Port(name='cl3')
            ]
        )
        component_cl2 = f.Component(
            name='CL2',
            resources=[
                f.NonConsumableResourceRequire(name='LT',
                                               value='medium'),
                f.ConsumableResource(name='DDTR', value=100)
            ],
            provides=[
                f.FunctionalProvide(ports=[
                    f.Port('cl2_a'),
                    f.Port('cl2_b')
                ]),
                f.FunctionalProvide(ports=[
                    f.Port('cl2_c'),
                    f.Port('cl2_d')
                ]),
            ],
            requires=[
                f.FunctionalRequire(
                    f.Port(name='storage'), num=1),
                f.FunctionalRequire(
                    f.Port(name='controller'), num=1)],
            conflicts=[
                f.Port(name='cl1'),
                f.Port(name='cl3')
            ]
        )
        z = f.Zephyrus(
            locations=[location_cl1, location_cl2],
            specifications=[
                f.StringValue(
                    '(Controller=1 and Collector=1)'),
                f.StringValue(
                    f.StringValue.SPEC_TOTAL_COST),
                f.StringValue(
                    f.StringValue.SPEC_SUM_COMPONENTS)
            ],
            components=[component_cl1, component_cl2],
            options=[
                f.StringValue(f.StringValue.OPT_NO_SIMMETRY_BREAKING),
                f.StringValue(f.StringValue.OPT_RUN_ONLY_ZEPHYRUS),
                f.StringValue(f.StringValue.OPT_SOLVER_LEX_GECODE)
            ],
            bind_preferences=[
                f.StringValue(f.StringValue.PREF_LOCAL)
            ]
        )
        _ = z.zephyrus_json()
        # print(j)
        # with open(zephyrus_test_path, 'w') as outfile:
        #     json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_from_dict(self):
        with open(zephyrus_input_path, 'r') as infile:
            z = f.Zephyrus.from_dict(json.loads(infile.read()))
        assert isinstance(z, f.Zephyrus)
        # print(z.zephyrus_json())


if __name__ == '__main__':
    unittest.main()
