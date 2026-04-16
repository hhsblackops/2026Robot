import math
import time
import rev
import commands2
from constants import IntakeConstants
"""
class IntakeDrawerSubsystem(commands2.Subsystem):
    def __init__(self):
        super().__init__()

        self.ld = rev.SparkMax(IntakeConstants.newdrawer_motor_id_2, rev.SparkMax.MotorType.kBrushless)
        self.rd = rev.SparkMax(IntakeConstants.newdrawer_motor_id, rev.SparkMax.MotorType.kBrushless)

    def set_speed(self, speed:float):
        
        self.ld.set(speed)
        self.rd.set(speed)

    def stop(self):
        
        self.ld.stopMotor()
        self.rd.stopMotor()

class Rollout(commands2.Command):
    def __init__(self, drawer: 'Rollout', speed: float = 0.3):
        super().__init__()
        self.drawer = drawer
        self.speed = speed
        self.addRequirements(drawer)

    def initialize (self):

        print("Drawering...")
        self.drawer.set_speed(self.speed) 

    def end(self, interrupted: bool):

        print("Stopping Drawer...")
        self.drawer.stop()

    def isFinished(self):
        return False
"""