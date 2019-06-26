import json
import unittest

import fogtorch
import zephyrus

base_project_path = '/home/spz/Developer/foehn'
# base_project_path = '/Users/zingaro/Developer/python/foehn'
fogtorch_input_path = base_project_path + '/data/fogtorch_input.json'
fogtorch_test_path = base_project_path + '/test/fogtorch_input.json'
zephyrus_input_path = base_project_path + '/data/zephyrus_input.json'
zephyrus_test_path = base_project_path + '/test/zephyrus_input.json'


class TestFogTorch(unittest.TestCase):

    # @unittest.skip
    def test_to_json_string(self):
        cloud1 = fogtorch.CloudPort(
            name='cloud1',
            software=[
                fogtorch.InstalledSoftware(name='linux', cost=0.0),
                fogtorch.InstalledSoftware(name='php', cost=0.0),
                fogtorch.InstalledSoftware(name='mySQL', cost=45.0),
                fogtorch.InstalledSoftware(name='python', cost=0.0)
            ],
            x=52.195097,
            y=3.0364791,
            hardware=fogtorch.HardwareConfiguration(
                cores=0,
                cores_cost=2.0,
                ram=0,
                ram_cost=3.0,
                storage=0,
                storage_cost=1.0
            )
        )
        cloud2 = fogtorch.CloudPort(
            name='cloud2',
            software=[
                fogtorch.InstalledSoftware(name='linux', cost=50.0),
                fogtorch.InstalledSoftware(name='php', cost=0.0),
                fogtorch.InstalledSoftware(name='mySQL', cost=60.0),
                fogtorch.InstalledSoftware(name='java', cost=0.0)
            ],
            x=44.123896,
            y=-122.781555,
            hardware=fogtorch.HardwareConfiguration(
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
        edge1 = fogtorch.FogPort(
            name='edge1',
            software=[
                fogtorch.InstalledSoftware(name='linux', cost=0.0),
                fogtorch.InstalledSoftware(name='php', cost=0.0),
                fogtorch.InstalledSoftware(name='mySQL', cost=15.0)
            ],
            x=43.740186,
            y=10.364619,
            hardware=fogtorch.HardwareConfiguration(
                cores=2,
                cores_cost=4.0,
                ram=4,
                ram_cost=5.0,
                storage=32,
                storage_cost=3.0
            )
        )
        edge2 = fogtorch.FogPort(
            name='edge2',
            software=[
                fogtorch.InstalledSoftware(name='linux', cost=0.0),
                fogtorch.InstalledSoftware(name='php', cost=0.0),
            ],
            x=43.7464449,
            y=10.4615923,
            hardware=fogtorch.HardwareConfiguration(
                cores=2,
                cores_cost=0.0,
                ram=4,
                ram_cost=0.0,
                storage=32,
                storage_cost=0.0
            )
        )
        ft = fogtorch.FogTorch(
            infrastructure=fogtorch.FogInfrastructure(
                cloud_nodes=[cloud1, cloud2],
                fog_nodes=[edge1, edge2],
                links=[
                    fogtorch.InfrastructureLink(
                        from_node_name='edge1',
                        to_node_name='cloud1',
                        download_requirements=[
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(latency=40,
                                                                bandwidth=5.25),
                                percentage=0.98
                            ),
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(latency=40,
                                                                bandwidth=2.25),
                                percentage=0.98
                            ),
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    ),
                    fogtorch.InfrastructureLink(
                        from_node_name='edge1',
                        to_node_name='cloud2',
                        download_requirements=[
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(latency=40,
                                                                bandwidth=5.25),
                                percentage=0.98
                            ),
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ],
                        upload_requirements=[
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(latency=40,
                                                                bandwidth=2.25),
                                percentage=0.98
                            ),
                            fogtorch.LinkRequirement(
                                qos_profile=fogtorch.QosProfile(
                                    latency="MAX_INT",
                                    bandwidth=0.00),
                                percentage=0.02
                            )
                        ]
                    )
                ],
                things=[
                    fogtorch.Thing(
                        name='fire_sensor_1',
                        thing_type='fire',
                        x=43.7464449,
                        y=10.4615923,
                        fog_node='edge1',
                        cost=0.01
                    ),
                    fogtorch.Thing(
                        name='lights_control_1',
                        thing_type='lights_control',
                        x=43.7464449,
                        y=10.4615923,
                        fog_node='edge1',
                        cost=0.03
                    )
                ]
            ),
            application=fogtorch.FogApplication(
                components=[
                    fogtorch.FogComponent(
                        name='IoTController',
                        softwares_required=[
                            zephyrus.Port(name='linux')
                        ],
                        hardware_required=
                        fogtorch.FogComponentHardwareRequirement(
                            vm_type='tiny',
                            cost=0.0
                        ),
                        things_required=[
                            fogtorch.ThingComponent(
                                name='fire_sensor_1',
                                link=fogtorch.LinkComponent(
                                    name='fire_sensor_1_link',
                                    to_latency=100,
                                    to_bandwidth=0.1,
                                    from_latency=100,
                                    from_bandwidth=0.5
                                ),
                                invokes=43200
                            ),
                            fogtorch.ThingComponent(
                                name='lights_control_1',
                                link=fogtorch.LinkComponent(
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
                    fogtorch.LinkComponent(
                        name='IoTController_DataStorage_link',
                        to_latency=160,
                        from_latency=160,
                        to_bandwidth=3.5,
                        from_bandwidth=0.5
                    ),
                    fogtorch.LinkComponent(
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
            ft = fogtorch.FogTorch.from_dict(json.loads(infile.read()))
        assert isinstance(ft, fogtorch.FogTorch)
        j = ft.to_json_string()
        # print(j)
        with open(fogtorch_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_to_zephyrus(self):
        with open(fogtorch_input_path, 'r') as infile:
            ft = fogtorch.FogTorch.from_dict(json.loads(infile.read()))
        z = ft.to_zephyrus()
        j = z.to_json_string()
        # print(j)
        with open(zephyrus_test_path, 'w') as outfile:
            json.dump(json.loads(j), outfile)


class TestZephyrus(unittest.TestCase):

    # @unittest.skip
    def test_to_json_string(self):
        location_cl1 = zephyrus.Location(
            name='LOC_CL1', number=1,
            resources=[
                zephyrus.NonConsumableResourceProvide(
                    name='LT',
                    values=['high'],
                    number=10
                ),
                zephyrus.ConsumableResource(name='DDTR', value=100)
            ],
            cost=0
        )
        location_cl2 = zephyrus.Location(
            name='LOC_CL2', number=1,
            resources=[
                zephyrus.NonConsumableResourceProvide(
                    name='LT',
                    values=['medium', 'high'],
                    number=10
                ),
                zephyrus.ConsumableResource(name='DDTR', value=100)
            ],
            cost=0
        )
        component_cl1 = zephyrus.Component(
            name='CL1',
            resources=[
                zephyrus.NonConsumableResourceRequire(name='LT', value='high'),
                zephyrus.ConsumableResource(name='DDTR', value=100)
            ],
            provides=[
                zephyrus.FunctionalProvide(ports=[
                    zephyrus.Port('cl1_a'),
                    zephyrus.Port('cl1_b')
                ]),
                zephyrus.FunctionalProvide(
                    ports=[
                        zephyrus.Port('cl1_c'),
                        zephyrus.Port('cl1_d')
                    ]),
            ],
            requires=[zephyrus.FunctionalRequire(zephyrus.Port(name='storage'),
                                                 num=1),
                      zephyrus.FunctionalRequire(
                          zephyrus.Port(name='controller'), num=1)],
            conflicts=[
                zephyrus.Conflict(port=zephyrus.Port(name='cl2')),
                zephyrus.Conflict(port=zephyrus.Port(name='cl3'))
            ]
        )
        component_cl2 = zephyrus.Component(
            name='CL2',
            resources=[
                zephyrus.NonConsumableResourceRequire(name='LT',
                                                      value='medium'),
                zephyrus.ConsumableResource(name='DDTR', value=100)
            ],
            provides=[
                zephyrus.FunctionalProvide(ports=[
                    zephyrus.Port('cl2_a'),
                    zephyrus.Port('cl2_b')
                ]),
                zephyrus.FunctionalProvide(ports=[
                    zephyrus.Port('cl2_c'),
                    zephyrus.Port('cl2_d')
                ]),
            ],
            requires=[
                zephyrus.FunctionalRequire(
                    zephyrus.Port(name='storage'), num=1),
                zephyrus.FunctionalRequire(
                    zephyrus.Port(name='controller'), num=1)],
            conflicts=[
                zephyrus.Conflict(port=zephyrus.Port(name='cl1')),
                zephyrus.Conflict(port=zephyrus.Port(name='cl3'))
            ]
        )
        z = zephyrus.Zephyrus(
            locations=[location_cl1, location_cl2],
            specifications=[
                zephyrus.Specification(
                    '(Controller=1 and Collector=1)'),
                zephyrus.Specification(
                    zephyrus.Specification.TOTAL_COST),
                zephyrus.Specification(
                    zephyrus.Specification.SUM_COMPONENTS)
            ],
            components=[component_cl1, component_cl2],
            options=[
                zephyrus.Option(zephyrus.Option.NO_SIMMETRY_BREAKING),
                zephyrus.Option(zephyrus.Option.RUN_ONLY_ZEPHYRUS),
                zephyrus.Option(zephyrus.Option.SOLVER_LEX_GECODE)
            ],
            bind_preferences=[
                zephyrus.BindPreference(zephyrus.BindPreference.LOCAL)
            ]
        )
        _ = z.to_json_string()
        # print(j)
        # with open(zephyrus_test_path, 'w') as outfile:
        #     json.dump(json.loads(j), outfile)

    # @unittest.skip
    def test_from_dict(self):
        with open(zephyrus_input_path, 'r') as infile:
            z = zephyrus.Zephyrus.from_dict(json.loads(infile.read()))
        assert isinstance(z, zephyrus.Zephyrus)
        # print(z.to_json_string())


if __name__ == '__main__':
    unittest.main()
