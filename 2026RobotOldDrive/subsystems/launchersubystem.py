import math
import time
import rev
from navx import AHRS
import commands2
from constants import LauncherConstants

class LaunchetyLauncherSubsystem(commands2.Subsystem):
    def __init__(self):
        
        self.LoveLL = rev.SparkMax(LauncherConstants.launch_launch_left_id, rev.SparkMax.MotorType.kBrushless)
        #self.LoveRL = rev.SparkMax(LauncherConstants.launch_launch_right_id, rev.SparkMax.MotorType.kBrushless)

    def set_speed(self, speed:float):
        
        self.LoveLL.set(speed)
        #self.LoveRL.set(-speed)

    def stop(self):
        
        self.LoveLL.stopMotor()
        #self.LoveRL.stopMotor()

class Shoot(commands2.Command):
    def __init__(self, launcher: 'Launcher', speed: float = 0.3):
        self.launcher = launcher
        self.speed = speed
        self.addRequirements(launcher)

    def initialize (self):

        print("Launching...")
        self.launcher.set_speed(self.speed) 

    def end(self, interrupted: bool):

        print("Stopping motors...")
        self.launcher.stop()

    def isFinished(self):
        return False