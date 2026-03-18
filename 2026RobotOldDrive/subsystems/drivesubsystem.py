from commands2 import SubsystemBase
from wpimath.geometry import Translation2d, Rotation2d
from wpimath.kinematics import (
    ChassisSpeeds,
    SwerveDrive4Kinematics,
    SwerveDrive4Odometry,
)

from subsystems.swervemodule import SwerveModule
import navx


class DriveSubsystem(SubsystemBase):
    def __init__(self):
        super().__init__()

        # Example module CAN IDs
        self.frontLeft = SwerveModule(1, 2, 0.0)
        self.frontRight = SwerveModule(3, 4, 0.0)
        self.backLeft = SwerveModule(5, 6, 0.0)
        self.backRight = SwerveModule(7, 8, 0.0)

        # Robot geometry in meters
        wheelBase = 0.55   # front-back spacing
        trackWidth = 0.55  # left-right spacing

        self.frontLeftLocation = Translation2d(wheelBase / 2.0, trackWidth / 2.0)
        self.frontRightLocation = Translation2d(wheelBase / 2.0, -trackWidth / 2.0)
        self.backLeftLocation = Translation2d(-wheelBase / 2.0, trackWidth / 2.0)
        self.backRightLocation = Translation2d(-wheelBase / 2.0, -trackWidth / 2.0)

        self.kinematics = SwerveDrive4Kinematics(
            self.frontLeftLocation,
            self.frontRightLocation,
            self.backLeftLocation,
            self.backRightLocation,
        )

        self.gyro = navx.AHRS.create_spi()

        self.odometry = SwerveDrive4Odometry(
            self.kinematics,
            self.getRotation2d(),
            (
                self.frontLeft.getPosition(),
                self.frontRight.getPosition(),
                self.backLeft.getPosition(),
                self.backRight.getPosition(),
            ),
        )

        self.maxSpeed = 4.0
        self.maxAngularSpeed = 3.0

    def getRotation2d(self) -> Rotation2d:
        # You may need to invert this depending on gyro orientation
        return Rotation2d.fromDegrees(-self.gyro.getAngle())

    def drive(self, xSpeed: float, ySpeed: float, rot: float, fieldRelative: bool):
        vx = xSpeed * self.maxSpeed
        vy = ySpeed * self.maxSpeed
        omega = rot * self.maxAngularSpeed

        if fieldRelative:
            chassisSpeeds = ChassisSpeeds.fromFieldRelativeSpeeds(
                vx,
                vy,
                omega,
                self.getRotation2d(),
            )
        else:
            chassisSpeeds = ChassisSpeeds(vx, vy, omega)

        states = self.kinematics.toSwerveModuleStates(chassisSpeeds)
        self.kinematics.desaturateWheelSpeeds(states, self.maxSpeed)

        self.frontLeft.setDesiredState(states[0])
        self.frontRight.setDesiredState(states[1])
        self.backLeft.setDesiredState(states[2])
        self.backRight.setDesiredState(states[3])

    def stop(self):
        self.frontLeft.stop()
        self.frontRight.stop()
        self.backLeft.stop()
        self.backRight.stop()

    def periodic(self):
        self.odometry.update(
            self.getRotation2d(),
            (
                self.frontLeft.getPosition(),
                self.frontRight.getPosition(),
                self.backLeft.getPosition(),
                self.backRight.getPosition(),
            ),
        )