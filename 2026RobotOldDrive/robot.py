#!/usr/bin/env python3
#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#

import wpilib
import wpilib.drive
import commands2
from subsystems.robotcontainer import RobotContainer


class MyRobot(commands2.TimedCommandRobot):
    def robotInit(self):
        self.container = RobotContainer()

    def robotPeriodic(self):
        commands2.CommandScheduler.getInstance().run()

    def autonomousInit(self):
        self.autoCommand = self.container.getAutonomousCommand()
        if self.autoCommand:
            self.autoCommand.schedule()

    def teleopInit(self):
        if hasattr(self, "autoCommand") and self.autoCommand:
            self.autoCommand.cancel()

if __name__ == "__main__":
    wpilib.run(MyRobot)