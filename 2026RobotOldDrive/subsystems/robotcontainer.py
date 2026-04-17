import commands2
import math
from commands2 import button
from subsystems.drivesubsystem import DriveSubsystem
from subsystems.limelight_camera import LimelightCamera, LaunchSpeedCalculator
from pathplannerlib.auto import PathPlannerAuto, AutoBuilder
from wpilib import DriverStation, Timer, SmartDashboard, SendableChooser
from helperes.custom_hid import CustomHID
from helperes.pose_estimator import PoseEstimator
#from commands.turn_to_apriltag import TurnToAprilTag
from subsystems.launchersubystem import LaunchetyLauncherSubsystem
from subsystems.launchersubystem import Shoot
from subsystems.freaking_feeder import FreakingFeederSubsystem
from subsystems.freaking_feeder import Feed
from subsystems.incredibleIntake import IncredibleIntakeSubsystem, Intake
#from subsystems.drawer import IntakeDrawerSubsystem, Rollout
from subsystems.launcherAim import LauncherAimSubsystem, Aim
#from subsystems.ladderclimbing import MotorSubsystem, SpinMotorCommand
from subsystems.newdrawer import MySubsystem, SpinMotorsCommand


class RobotContainer:
    """
    This class is where the bulk of the robot should be declared. Since Command-based is a
    "declarative" paradigm, very little robot logic should actually be handled in the :class:`.Robot`
    periodic methods (other than the scheduler calls). Instead, the structure of the robot (including
    subsystems, commands, and button mappings) should be declared here.
    """

    def __init__(self) -> None:
        self.timer = Timer()
        self.timer.start()
        self.pose_estimator = PoseEstimator()
        self.robot_drive = DriveSubsystem(self.timer, self.pose_estimator)
        self.camera = LimelightCamera("limelight-pickup")
        self.launcher = LaunchetyLauncherSubsystem()
        self.feed = FreakingFeederSubsystem()
        self.intake = IncredibleIntakeSubsystem()
        #self.drawer = IntakeDrawerSubsystem()
        self.aim = LauncherAimSubsystem()
        #self.motor = MotorSubsystem()
        self.newdrawer = MySubsystem()

        # Setup driver & operator controllers.
        self.driver_controller_raw = CustomHID(0, "xbox")

        # Perform setup as normal, unless tuning mode is enabled.
        
        self.robot_drive.setDefaultCommand(commands2.cmd.run(
            lambda: self.robot_drive.drive_2ok(
                self.driver_controller_raw.get_axis_squared("LY", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("LX", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("RX", 0.06) * (7 * 2 * math.pi),
                #True
                True
            ), self.robot_drive
        ))
        

        # Add a flag to track the drawer state
        self.drawer_locked = False

        # Setup for all event-trigger commands.
        self.configureTriggersDefault()

        # Load the autonomous paths
        self.autoChooser = AutoBuilder.buildAutoChooser()
        SmartDashboard.putData("Auto Chooser", self.autoChooser)

    def build_auto_command(self) -> commands2.Command:
        # Example: drive forward for 2 seconds, then stop
        return (
            commands2.cmd.run(
                lambda: self.robot_drive.drive_2ok(1.5, 0.0, 0.0, True),  # forward m/s-ish (depends on your implementation)
                self.robot_drive
            )
            .withTimeout(2.0)
            .andThen(commands2.cmd.runOnce(
                lambda: self.robot_drive.drive_2ok(0.0, 0.0, 0.0, True),
                self.robot_drive
            ))
        )
    
    def getAutonomousCommand():
        # This method loads the auto when it is called, however, it is recommended
        # to first load your paths/autos when code starts, then return the
        # pre-loaded auto/path
        return PathPlannerAuto('CenterAuto')
    '''
    def getAutonomousCommand(self) -> commands2.Command:
        """
        Return the autonomous command to be run during the autonomous period.
        """
        return PathPlannerAuto(
            path=self.auto_paths["Example Path"],  # Replace with your path name
            driveSubsystem=self.robot_drive,
            poseEstimator=self.pose_estimator,
            eventMap={},  # Optional: Add event markers if needed
            maxSpeed=3.0,
            maxAcceleration=3.0
        )
    '''
    
    def configureTriggersDefault(self) -> None:
        """Used to set up any commands that trigger when a measured event occurs."""
        
        button.Trigger(lambda: DriverStation.isTeleopEnabled()).onTrue(
            commands2.cmd.runOnce(lambda: self.robot_drive.set_alliance(), self.robot_drive))
        button.Trigger(lambda: DriverStation.isDSAttached()).onTrue(
            commands2.cmd.runOnce(lambda: self.robot_drive.set_alliance(), self.robot_drive))
        

        # Move balls up to launcher with RB
        button.Trigger(lambda: self.driver_controller_raw.get_button("RB")).whileTrue(    
            Feed(self.feed, -2.0)
        )
        
        # Launch balls out of main drum with R
        button.Trigger(lambda: self.driver_controller_raw.get_trigger("R", 0.1)).whileTrue(
            Shoot(self.launcher, 0.45)
        )

        """
        #LIMELIGHTLAUNCHERTest
        button.Trigger(lambda: self.driver_controller_raw.get_trigger("R", 0.1)).whileTrue(
            commands2.cmd.run(lambda: self._shoot_from_distance(), self.launcher)
        )
        """

        
        # Intake Balls at the back with LB
        button.Trigger(lambda: self.driver_controller_raw.get_button("LB")).whileTrue(
            Intake(self.intake, 0.9)
        )

        # Make Drawer Roll Out with Y (only if not locked)
        button.Trigger(lambda: self.driver_controller_raw.get_button("Y")).onTrue(
            commands2.cmd.runOnce(self.roll_out_drawer, self.newdrawer)
        )
        """
        # RotateToAngle with X question Mark?
        button.Trigger(lambda: self.driver_controller_raw.get_button("X")).onTrue(
            RotateToAngle(self.newdrawer, 45.0)
        )
        """

        # Make Drawer Roll In with A (unlock after rolling in)
        button.Trigger(lambda: self.driver_controller_raw.get_button("A")).onTrue(
            commands2.cmd.runOnce(self.roll_in_drawer, self.newdrawer)
        )
        
        # Aim Up with Up on the D-Pad
        button.Trigger(lambda: self.driver_controller_raw.get_d_pad_pull("N")).onTrue(
            Aim(self.aim, 0.2).withTimeout(0.1).andThen(
            commands2.cmd.runOnce(lambda: self.aim.hold_position(0.025), self.aim)
            )
        )   

        # Aim Down with Down on the D-Pad
        button.Trigger(lambda: self.driver_controller_raw.get_d_pad_pull("S")).onTrue(
            Aim(self.aim, -0.2).withTimeout(0.1).andThen(
            commands2.cmd.runOnce(lambda: self.aim.hold_position(0.025), self.aim)
            )
        )

        """

        # Reset gyro with W d_pad

        button.Trigger(lambda: self.driver_controller_raw.get_d_pad_pull("W")).onTrue(
        commands2.cmd.runOnce(self.robot_drive.zero_heading, self.robot_drive)   
        )
        """

    def roll_out_drawer(self) -> None:
        '''Roll the drawer out and lock it.'''
        print("Rolling out drawer...")
        SpinMotorsCommand(self.newdrawer, rotations=9.0).schedule()
        self.drawer_locked = True  # Lock the drawer after rolling out

    def roll_in_drawer(self) -> None:
        '''Roll the drawer in and unlock it.'''
        print("Rolling in drawer...")
        SpinMotorsCommand(self.newdrawer, rotations=0.0).schedule()
        self.drawer_locked = False  # Unlock the drawer after rolling in
        
    """
    def _shoot_from_distance(self):
        distance = self.camera.getDistanceMeters()
        if self.camera.hasTarget() and distance > 0:
            speed = LaunchSpeedCalculator.get_speed(distance)
        else:
            speed = 0.45  # fallback speed if no target
        self.launcher.set_speed(speed)  # adjust to match your launcher method name
    """