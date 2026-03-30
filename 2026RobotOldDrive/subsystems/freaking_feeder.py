import math
import time
import rev
import commands2
from constants import LauncherConstants

class FreakingFeederSubsystem(commands2.Subsystem):
    def __init__(self):
        
        self.FrFeed = rev.SparkMax(LauncherConstants.launch_feed_id, rev.SparkMax.MotorType.kBrushless)

    def set_speed(self, speed:float):
        
        self.FrFeed.set(speed)

    def stop(self):
        
        self.FrFeed.stopMotor()

class Feed(commands2.Command):
    def __init__(self, feed: 'Feed', speed: float = 0.3):
        self.feed = feed
        self.speed = speed
        self.addRequirements(feed)

    def initialize (self):

        print("Launching...")
        self.feed.set_feed_speed(self.speed) 

    def end(self, interrupted: bool):

        print("Stopping motors...")
        self.feed.stop()

    def isFinished(self):
        return False