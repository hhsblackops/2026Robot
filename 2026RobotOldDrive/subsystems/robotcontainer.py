import commands2
import math
from commands2 import button
from subsystems.drivesubsystem import DriveSubsystem
#from subsystems.limelight_camera import LimelightCamera
from pathplannerlib.auto import PathPlannerAuto
from wpilib import DriverStation, Timer
from helperes.custom_hid import CustomHID
from helperes.pose_estimator import PoseEstimator
#from commands.turn_to_apriltag import TurnToAprilTag
from subsystems.launchersubystem import LaunchetyLauncherSubsystem
from subsystems.launchersubystem import Shoot
from subsystems.freaking_feeder import FreakingFeederSubsystem
from subsystems.freaking_feeder import Feed
from subsystems.incredibleIntake import IncredibleIntakeSubsystem, Intake
from subsystems.drawer import IntakeDrawerSubsystem, Rollout
from subsystems.launcherAim import LauncherAimSubsystem, Aim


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
        #self.camera = LimelightCamera("limelight-pickup")
        self.launcher = LaunchetyLauncherSubsystem()
        self.feed = FreakingFeederSubsystem()
        self.intake = IncredibleIntakeSubsystem()
        self.drawer = IntakeDrawerSubsystem()
        self.aim = LauncherAimSubsystem()



        # Setup driver & operator controllers.
        self.driver_controller_raw = CustomHID(0, "xbox")

        # Perform setup as normal, unless tuning mode is enabled.
        
        self.robot_drive.setDefaultCommand(commands2.cmd.run(
            lambda: self.robot_drive.drive_2ok(
                self.driver_controller_raw.get_axis_squared("LY", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("LX", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("RX", 0.06) * (-7 * 2 * math.pi),
                #True
                False
            ), self.robot_drive
        ))
        

        # Add a flag to track the drawer state
        self.drawer_locked = False

        # Setup for all event-trigger commands.
        self.configureTriggersDefault()
    
    
    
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
        return PathPlannerAuto('Example Path')
    
    def configureTriggersDefault(self) -> None:
        """Used to set up any commands that trigger when a measured event occurs."""
        
        button.Trigger(lambda: DriverStation.isTeleopEnabled()).onTrue(
            commands2.cmd.runOnce(lambda: self.robot_drive.set_alliance(), self.robot_drive))
        button.Trigger(lambda: DriverStation.isDSAttached()).onTrue(
            commands2.cmd.runOnce(lambda: self.robot_drive.set_alliance(), self.robot_drive))
        

        # Hold for Parking Brake.
        # button.Trigger(lambda: self.driver_controller_raw.get_trigger("L", 0.05)).whileTrue(
        #     commands2.cmd.run(lambda: self.robot_drive.drive_lock(), self.robot_drive))


        # Hold for Slow Mode, variable based on depth of Trigger.
        #button.Trigger(lambda: self.driver_controller_raw.get_trigger("R", 0.05)).whileTrue(
        #    commands2.cmd.run(lambda: self.robot_drive.drive_slow(
        #        self.driver_controller_raw.get_axis_squared("LY", 0.06) * 5.06,
        #        self.driver_controller_raw.get_axis_squared("LX", 0.06) * 5.06,
        #        self.driver_controller_raw.get_axis("RX", 0.06),
        #        True,
        #        self.driver_controller_raw.refine_trigger("R", 0.05, 0.8, 0.3)), self.robot_drive))

        # Press any direction on the D-pad to enable PID snap to that equivalent angle based on field orientation

        '''
        button.Trigger(lambda: self.driver_controller_raw.get_d_pad_pull("N")).toggleOnTrue(
            commands2.cmd.run(lambda: self.robot_drive.snap_drive(
                self.driver_controller_raw.get_axis_squared("LY", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("LX", 0.06) * 5.06,
                180
            ), self.robot_drive))
        button.Trigger(lambda: self.driver_controller_raw.get_d_pad_pull("S")).toggleOnTrue(
            commands2.cmd.run(lambda: self.robot_drive.snap_drive(
                self.driver_controller_raw.get_axis_squared("LY", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("LX", 0.06) * 5.06,
                0
            ), self.robot_drive))
        button.Trigger(lambda: self.driver_controller_raw.get_d_pad_pull("E")).toggleOnTrue(
            commands2.cmd.run(lambda: self.robot_drive.snap_drive(
                self.driver_controller_raw.get_axis_squared("LY", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("LX", 0.06) * 5.06,
                60
            ), self.robot_drive))
        button.Trigger(lambda: self.driver_controller_raw.get_d_pad_pull("W")).toggleOnTrue(
            commands2.cmd.run(lambda: self.robot_drive.snap_drive(
                self.driver_controller_raw.get_axis_squared("LY", 0.06) * 5.06,
                self.driver_controller_raw.get_axis_squared("LX", 0.06) * 5.06,
                300
            ), self.robot_drive))
        '''
        """
        button.Trigger(lambda: self.driver_controller_raw.get_button("A")).whileTrue(
            x = self.camera.getX()
            print(f"CameraX: {x}")
            turn_speed = -0.005 * x

            )
        """
        """
        def turn_to_object():
            x = self.camera.getX()
            print(f"x={x}")
            turn_speed = -0.005 * x
            self.robot_drive.rotate(turn_speed)
            # if you want your robot to slowly chase that object... replace this line above with: self.robotDrive.arcadeDrive(0.1, turn_speed)

        bButton = button.Trigger(lambda: self.driver_controller_raw.get_button("B"))
        bButton.whileTrue(commands2.RunCommand(turn_to_object, self.robot_drive))
        bButton.onFalse(commands2.InstantCommand(lambda: self.robot_drive.drive(0, 0, 0, False, False)))
        """

        """
        # Hold button to face any tag
        button.Trigger(lambda: self.driver_controller_raw.get_button("X")).whileTrue(
            TurnToAprilTag(self.robot_drive, self.camera, max_tx_deg_for_finish=1.0))

        # Or: face ONLY tag 7
        button.Trigger(lambda: self.driver_controller_raw.get_button("Y")).whileTrue(
            TurnToAprilTag(self.robot_drive, self.camera, max_tx_deg_for_finish=1.0, target_tag_id=7))
        """

        # Move balls up to launcher with RB
        button.Trigger(lambda: self.driver_controller_raw.get_button("RB")).whileTrue(    
            Feed(self.feed, -2.0)
        )
        
        # Launch balls out of main drum with R
        button.Trigger(lambda: self.driver_controller_raw.get_trigger("R", 0.1)).whileTrue(
            Shoot(self.launcher, 0.45)
        )
        
        # Intake Balls at the back with LB
        button.Trigger(lambda: self.driver_controller_raw.get_button("LB")).whileTrue(
            Intake(self.intake, 0.9)
        )

        # Make Drawer Roll Out with Y (only if not locked)
        '''
        button.Trigger(lambda: self.driver_controller_raw.get_button("Y") and not self.drawer_locked).onTrue(
            commands2.cmd.runOnce(self.roll_out_drawer, self.drawer)
        )
        '''
        
        
        button.Trigger(lambda: self.driver_controller_raw.get_button("Y")).onTrue(
            commands2.cmd.runOnce(self.roll_out_drawer, self.drawer)
        )
        
        

        # Make Drawer Roll In with A (unlock after rolling in)
        button.Trigger(lambda: self.driver_controller_raw.get_button("A") and self.drawer_locked).onTrue(
            commands2.cmd.runOnce(self.roll_in_drawer, self.drawer)
        )

        # Make Drawer Come in a little bit at a time with B
        button.Trigger(lambda: self.driver_controller_raw.get_button("B")).onTrue(
            Rollout(self.drawer, -0.2).withTimeout(0.2)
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

        # Zero robot orientation with Start button on joystick 1
        button.Trigger(lambda: self.driver_controller_raw.get_button("X")).onTrue(
            commands2.cmd.runOnce(self.robot_drive.zero_heading, self.robot_drive)
        )

    def roll_out_drawer(self) -> None:
        """Roll the drawer out and lock it."""
        Rollout(self.drawer, 0.6).withTimeout(3.7).schedule()
        self.drawer_locked = True  # Lock the drawer after rolling out

    def roll_in_drawer(self) -> None:
        """Roll the drawer in and unlock it."""
        Rollout(self.drawer, -0.6).withTimeout(3.7).schedule()
        self.drawer_locked = False  # Unlock the drawer after rolling in
        
        '''
        islaunching = button.Trigger(lambda: self.driver_controller_raw.get_button("A"))

        if islaunching == True:
            while True:
                Shoot(self.launcher, .6)
        
        if islaunching == True:
            commands2.WaitCommand(1.0)
            while True:
                Feed(self.feed, .3)
        '''

        