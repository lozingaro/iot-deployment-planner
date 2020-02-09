class DeploymentPlanner(object):
    def encode(self, input_filepath):
        system_desc = self.foo(input_filepath)
        return system_desc

    def optimize(self, system_desc):
        plan = self.foo(system_desc)
        return plan

    def decode(self, plan):
        output = self.foo(plan)
        return output

    def foo(self, param):
        self.param = param
        return self.param
