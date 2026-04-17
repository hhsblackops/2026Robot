"""
The constants module is a convenience place for teams to hold robot-wide
numerical or boolean constants. Don't use this for any other purpose!
"""

#These all need to be adjusted as well for the new robot. -Tristan


import math
from pathplannerlib.config import ModuleConfig, PIDConstants
from wpimath.system.plant import DCMotor
from wpimath.geometry import Translation2d, Pose2d
from wpimath.kinematics import SwerveDrive4Kinematics
from wpimath.trajectory import TrapezoidProfileRadians
from wpimath.units import feetToMeters

class DriveConstants:
    wheel_diameter = 0.1016  # meters
    wheel_circumference = wheel_diameter * math.pi
    drive_gear_ratio = 6.12
    angle_gear_ratio = 18.75
    #Was 21.43

    # d_velocity_conversion_factor = 0.0007885761
    # d_position_conversion_factor = 0.047314566  # L2 ratio is 6.746031745
    d_position_conversion_factor = wheel_circumference / drive_gear_ratio
    d_velocity_conversion_factor = d_position_conversion_factor / 60  # Conversion from rot/min to m/s
    kMaxSpeed = 5.06  # Set max speed in m/s 10
    # kMaxSpeedTeleop = kMaxSpeed * 1.75
    kMaxAngularSpeed = 7  # Set max rotation speed rot/s 20
    # kMaxAngularSpeedTeleop = kMaxAngularSpeed * 1.75
    kGyroReversed = True

    # 0.52705 for all of these at first
    m_FL_location = Translation2d(0.52705 / 2, 0.52705 / 2)
    m_FR_location = Translation2d(0.52705 / 2, -0.52705 / 2)
    m_BL_location = Translation2d(-0.52705 / 2, 0.52705 / 2)
    m_BR_location = Translation2d(-0.52705 / 2, -0.52705 / 2)
    m_kinematics = SwerveDrive4Kinematics(m_FL_location, m_FR_location, m_BL_location, m_BR_location)

    snap_controller_PID = [0.051, 0, 0]  # 0.01
    turret_controller_PID = [0.08, 0, 0.0001]
    clt_controller_PID = [0.04, 0, 0]  # 11
    drive_controller_PID = [2, 0, 0]
    azimuth_controller_PID = [1.8, 0, 0]
    drive_controller_FF = [0.18 / 12, 2.35, 0.44]  # n/a, 2.35, 0.44

    closed_loop_ramp = 0.1  # was 0.0
    open_loop_ramp = 0.25
    drive_current_limit = 50  # was 60
    azimuth_current_limit = 20  # Was 30

    balance_PID = [0.01, 0, 0]

    slew_rate_drive = 130  # 50  # 110
    slew_rate_turn = 0

    # ob_drive_pid = [0, 0, 0, 1/16.6] need to convert to meters, bud
    #ob_drive_pid = [0.25, 0, 0.01, 1 / feetToMeters(16.6)]
    ob_drive_pid = [0.25, 0, 0.01, 0]
    ob_steer_pid = [6.5, 0, 0.1, 0]

class AutoConstants:
    kMaxSpeedMetersPerSecond = DriveConstants.kMaxSpeed
    kMaxAccelerationMetersPerSecondSquared = 0.5

    kPXController = 5.2  # Previously 5.2
    kIXController = 0
    kDXController = 0
    kPThetaController = 5.2  # Previously 5.2
    kThetaControllerConstraints = TrapezoidProfileRadians.Constraints(kMaxSpeedMetersPerSecond,
                                                                      kMaxAccelerationMetersPerSecondSquared)
    max_module_speed = kMaxSpeedMetersPerSecond  # * 0.8
    module_distance = 0.52705  # in m
    # module_radius_from_center = math.sqrt(pow((module_distance / 2), 2) + pow((module_distance / 2), 2))
    module_radius_from_center = 0.372681

    # -----------------------------------------------------------------
    # PATHPLANNER PID CONSTANTS
    # -----------------------------------------------------------------
    # Translation PID controls how the robot corrects its X/Y position (forward/side to side)
    kTranslationPID = PIDConstants(5.0, 0.0, 0.0)

    # Rotation PID controls how the robot corrects its heading (spinning)
    kRotationPID = PIDConstants(5.0, 0.0, 0.0)

    # -----------------------------------------------------------------
    # ROBOT PHYSICAL PROPERTIES FOR PATHPLANNER
    # -----------------------------------------------------------------
    # Mass in kg (approximate with bumper and battery)
    kRobotMassKg = 35.0
   
    # Moment of Inertia (MOI) in kg-m^2.
    kRobotMOI = 4.5

class OIConstants:
    kDriverControllerPort = 0
    kOperatorControllerPort = 1

class ModuleConstants:

    fr_drive_id = 6
    # Was 8
    fr_turn_id = 5
    fr_encoder_id = 6
    fr_zero_offset = 0.0535399

    fl_drive_id = 4
    fl_turn_id = 3
    fl_encoder_id = 4
    fl_zero_offset = 0.4340526

    br_drive_id = 8
    br_turn_id = 7
    br_encoder_id = 8
    br_zero_offset = 0.2379707


    bl_drive_id = 10
    bl_turn_id = 9
    # Was 5
    bl_encoder_id = 10
    bl_zero_offset = 0.2526426

    module_config = ModuleConfig(
        0.0508, 
        4.9,
        1.0, 
        DCMotor.neoVortex(), 
        40, 
        1)

    half_width = 0.3
    half_length = 0.3

    module_offsets = [
        Translation2d(half_length,  half_width),   # Front Left
        Translation2d(half_length, -half_width),   # Front Right
        Translation2d(-half_length, half_width),   # Back Left
        Translation2d(-half_length, -half_width),  # Back Right
    ]

class LauncherConstants:
    launch_launch_left_id = 20
    launch_launch_right_id = 2
    launch_feed_id = 11
    launch_aim_id = 14

class ClimbConstants:
    climber_motor_id = 22

class IntakeConstants:
    intake_id = 13
    ldrawer_id = 12

    launch_gear_ratio = 0.33
    degrees_per_rotation = 360.0
    newdrawer_motor_id = 22
    newdrawer_motor_id_2 = 21