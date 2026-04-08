"""
import math
import time
import rev
import commands2
from constants import LauncherConstants

class LauncherHoldSubsystem(commands2.Subsystem):
    def __init__(self):
        super().__init__()

        self.lh = rev.SparkMax(LauncherConstants.launch_aim_id, rev.SparkMax.MotorType.kBrushless)

    def set_speed(self, speed:float):
        
        self.lh.set(speed)

    def stop(self):
        
        self.lh.stopMotor()

class Hold(commands2.Command):
    def __init__(self, hold: 'Hold', speed: float = 0.3):
        super().__init__()
        self.hold = hold
        self.speed = speed
        self.addRequirements(hold)

    def initialize (self):

        print("Holding...")
        self.hold.set_speed(self.speed) 

    def end(self, interrupted: bool):

        print("Stopping aimer...")
        self.hold.stop()

    def isFinished(self):
        return False
"""