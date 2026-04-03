import math
import time
import rev
import commands2
from constants import IntakeConstants

class IncredibleIntakeSubsystem(commands2.Subsystem):
    def __init__(self):
        
        self.ii = rev.SparkMax(IntakeConstants.intake_id, rev.SparkMax.MotorType.kBrushless)

    def set_speed(self, speed:float):
        
        self.ii.set(speed)

    def stop(self):
        
        self.ii.stopMotor()

class Intake(commands2.Command):
    def __init__(self, intake: "Intake", speed: float = 0.3):
        self.intake = intake
        self.speed = speed
        self.addRequirements(intake)

    def initialize (self):

        print("Launching...")
        self.intake.set_speed(self.speed) 

    def end(self, interrupted: bool):

        print("Stopping motors...")
        self.intake.stop()

    def isFinished(self):
        return False