import math
import time
import rev
import commands2
from constants import LauncherConstants

class LauncherAimSubsystem(commands2.Subsystem):
    def __init__(self):
        super().__init__()

        self.ld = rev.SparkMax(LauncherConstants.launch_aim_id, rev.SparkMax.MotorType.kBrushless)

    def set_speed(self, speed:float):
        
        self.ld.set(speed)

    def stop(self):
        
        self.ld.stopMotor()


class Aim(commands2.Command):
    def __init__(self, aim: 'Aim', speed: float = 0.3):
        super().__init__()
        self.aim = aim
        self.speed = speed
        self.addRequirements(aim)

    def initialize (self):

        print("Aiming...")
        self.aim.set_speed(self.speed) 

    def end(self, interrupted: bool):

        print("Stopping aimer...")
        self.aim.stop()

    def isFinished(self):
        return False