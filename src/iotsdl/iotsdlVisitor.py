# Generated from /Volumes/SD128/Developer/iot-deployment-planner/data/grammar/iotsdl.g4 by ANTLR 4.8
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .iotsdlParser import iotsdlParser
else:
    from iotsdlParser import iotsdlParser

# This class defines a complete generic visitor for a parse tree produced by iotsdlParser.

class iotsdlVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by iotsdlParser#system.
    def visitSystem(self, ctx:iotsdlParser.SystemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#application.
    def visitApplication(self, ctx:iotsdlParser.ApplicationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#software_component.
    def visitSoftware_component(self, ctx:iotsdlParser.Software_componentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#required_hardware.
    def visitRequired_hardware(self, ctx:iotsdlParser.Required_hardwareContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#required_thing.
    def visitRequired_thing(self, ctx:iotsdlParser.Required_thingContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#required_qos_profile.
    def visitRequired_qos_profile(self, ctx:iotsdlParser.Required_qos_profileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#qos_profile.
    def visitQos_profile(self, ctx:iotsdlParser.Qos_profileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#desired_link.
    def visitDesired_link(self, ctx:iotsdlParser.Desired_linkContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#infrastructure.
    def visitInfrastructure(self, ctx:iotsdlParser.InfrastructureContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#available_nodes.
    def visitAvailable_nodes(self, ctx:iotsdlParser.Available_nodesContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#node.
    def visitNode(self, ctx:iotsdlParser.NodeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#provided_consumable.
    def visitProvided_consumable(self, ctx:iotsdlParser.Provided_consumableContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#provided_hardware.
    def visitProvided_hardware(self, ctx:iotsdlParser.Provided_hardwareContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#existing_link.
    def visitExisting_link(self, ctx:iotsdlParser.Existing_linkContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#provided_qos.
    def visitProvided_qos(self, ctx:iotsdlParser.Provided_qosContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by iotsdlParser#deployed_thing.
    def visitDeployed_thing(self, ctx:iotsdlParser.Deployed_thingContext):
        return self.visitChildren(ctx)



del iotsdlParser