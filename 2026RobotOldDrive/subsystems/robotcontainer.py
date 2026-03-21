"""
import commands2
import math
from commands2 import button
from wpilib import DriverStation, Timer

import wpilib
from commands2 import RunCommand
from subsystems.drivesubsystem import DriveSubsystem


class RobotContainer:
    def __init__(self):
        self.driverController = wpilib.XboxController(0)
        self.drive = DriveSubsystem()

        self.drive.setDefaultCommand(
            RunCommand(
                lambda: self.drive.drive(
                    -self.driverController.getLeftY(),   # forward/back
                    -self.driverController.getLeftX(),   # strafe
                    -self.driverController.getRightX(),  # rotate
                    fieldRelative=True,
                ),
                self.drive,
            )
        )

    def getAutonomousCommand(self):
        return None
"""