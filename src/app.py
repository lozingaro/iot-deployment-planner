import sys

from planner import DeploymentPlanner


def main(input_filepath=None):
    planner = DeploymentPlanner()
    system_desc = planner.encode(input_filepath)
    plan = planner.optimize(system_desc)
    output = planner.decode(plan)
    print(output)


if __name__ == '__main__':
    main(sys.argv[1])
