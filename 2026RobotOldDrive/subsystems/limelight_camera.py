#
# Copyright (c) FIRST and other WPILib contributors.
# Open Source Software; you can modify and/or share it under the terms of
# the WPILib BSD license file in the root directory of this project.
#


from wpilib import Timer
from commands2 import Subsystem
from ntcore import NetworkTableInstance
import math


class LimelightCamera(Subsystem):
    camera_height_meters = 0.5
    target_height_meters = 1.45
    camera_pitch_radians = math.radians(30.0)
    
    
    def __init__(self, cameraName: str) -> None:
        super().__init__()

        self.cameraName = _fix_name(cameraName)

        instance = NetworkTableInstance.getDefault()
        self.table = instance.getTable(self.cameraName)
        self._path = self.table.getPath()

        self.pipelineIndexRequest = self.table.getDoubleTopic("pipeline").publish()
        self.pipelineIndex = self.table.getDoubleTopic("getpipe").getEntry(-1)
        # "cl" and "tl" are additional latencies in milliseconds

        self.ledMode = self.table.getIntegerTopic("ledMode").getEntry(-1)
        self.camMode = self.table.getIntegerTopic("camMode").getEntry(-1)
        self.tx = self.table.getDoubleTopic("tx").getEntry(0.0)
        self.ty = self.table.getDoubleTopic("ty").getEntry(0.0)
        self.ta = self.table.getDoubleTopic("ta").getEntry(0.0)
        self.hb = self.table.getIntegerTopic("hb").getEntry(0)
        self.lastHeartbeat = 0
        self.lastHeartbeatTime = 0
        self.heartbeating = False

        self.tid = self.table.getDoubleTopic("tid").getEntry(-1.0)  # Add this for tag ID

    def setPipeline(self, index: int):
        self.pipelineIndexRequest.set(float(index))

    def getPipeline(self) -> int:
        return int(self.pipelineIndex.get(-1))

    # Gets how much area of the camera the target takes up
    def getA(self) -> float:
        return self.ta.get()

    # Gets how far left/right the target is
    def getX(self) -> float:
        return self.tx.get()

    # Gets how far up/down the target is
    def getY(self) -> float:
        return self.ty.get()

    def getHB(self) -> float:
        return self.hb.get()

    def hasDetection(self):
        if self.getX() != 0.0 and self.heartbeating:
            return True

    def getSecondsSinceLastHeartbeat(self) -> float:
        return Timer.getFPGATimestamp() - self.lastHeartbeatTime

    def periodic(self) -> None:
        now = Timer.getFPGATimestamp()
        heartbeat = self.getHB()
        if heartbeat != self.lastHeartbeat:
            self.lastHeartbeat = heartbeat
            self.lastHeartbeatTime = now
        heartbeating = now < self.lastHeartbeatTime + 5  # no heartbeat for 5s => stale camera
        if heartbeating != self.heartbeating:
            print(f"Camera {self.cameraName} is " + ("UPDATING" if heartbeating else "NO LONGER UPDATING"))
        self.heartbeating = heartbeating

    def hasTarget(self) -> bool:
        """Returns True if the Limelight sees a valid target."""
        return self.table.getEntry("tv").getDouble(0.0) == 1.0

    def getTagID(self) -> int:
        """Returns the ID of the currently tracked AprilTag."""
        return int(self.tid.get(-1.0))

    def getDistanceMeters(self) -> float:
        """
        Estimates distance to the AprilTag using vertical angle trig.
        Returns 0.0 if no valid target is visible.
        """
        if not self.hasDetection():
            return 0.0

        angle_to_target = self.camera_pitch_radians + math.radians(self.getY())

        if math.tan(angle_to_target) == 0:
            return 0.0

        return (self.target_height_meters - self.camera_pitch_radians) / math.tan(angle_to_target)


def _fix_name(name: str):
    if not name:
        name = "limelight"
    return name

class LaunchSpeedCalculator(Subsystem):
    # (distance_meters, launcher_speed) pairs
    # Fill these in during practice by testing at each distance!
    LOOKUP_TABLE = [
        (1.0, 0.30),
        (2.0, 0.40),
        (3.0, 0.52),
        (4.0, 0.63),
        (5.0, 0.75),
    ]

    @staticmethod
    def get_speed(distance_meters: float) -> float:
        table = LaunchSpeedCalculator.LOOKUP_TABLE

        # Clamp to table bounds
        if distance_meters <= table[0][0]:
            return table[0][1]
        if distance_meters >= table[-1][0]:
            return table[-1][1]

        # Interpolate between two nearest entries
        for i in range(len(table) - 1):
            d1, s1 = table[i]
            d2, s2 = table[i + 1]
            if d1 <= distance_meters <= d2:
                t = (distance_meters - d1) / (d2 - d1)
                return s1 + t * (s2 - s1)

        return 0.45  # fallback