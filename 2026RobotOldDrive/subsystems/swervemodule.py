import math
import rev
from wpimath.geometry import Rotation2d
from wpimath.kinematics import SwerveModulePosition, SwerveModuleState


class SwerveModule:
    def __init__(self, driveMotorID: int, turnMotorID: int, angleOffsetRadians: float = 0.0):
        self.driveMotor = rev.SparkMax(
            driveMotorID,
            rev.SparkMax.MotorType.kBrushless,
        )
        self.turnMotor = rev.SparkMax(
            turnMotorID,
            rev.SparkMax.MotorType.kBrushless,
        )

        self.driveEncoder = self.driveMotor.getEncoder()
        self.turnEncoder = self.turnMotor.getEncoder()

        self.angleOffsetRadians = angleOffsetRadians

        # TODO:
        # 1. Set current limits / brake mode
        # 2. Configure encoder conversion factors
        # 3. Replace relative turn angle with absolute encoder if you have one
        # 4. Add PID for steering motor

    def getAngle(self) -> Rotation2d:
        # Placeholder:
        # this assumes your turn encoder reports radians directly after conversion factors
        return Rotation2d(self.turnEncoder.getPosition() + self.angleOffsetRadians)

    def getState(self) -> SwerveModuleState:
        # Placeholder:
        # this assumes your drive encoder reports meters/sec after conversion factors
        return SwerveModuleState(
            self.driveEncoder.getVelocity(),
            self.getAngle(),
        )

    def getPosition(self) -> SwerveModulePosition:
        # Placeholder:
        # this assumes your drive encoder reports meters after conversion factors
        return SwerveModulePosition(
            self.driveEncoder.getPosition(),
            self.getAngle(),
        )

    def setDesiredState(self, desiredState: SwerveModuleState):
        currentAngle = self.getAngle()

        optimized = SwerveModuleState.optimize(desiredState, currentAngle)

        # Super basic open-loop version:
        # Replace these with closed-loop control later
        driveOutput = optimized.speed / 4.0   # 4 m/s rough placeholder max
        turnError = optimized.angle.radians() - currentAngle.radians()

        # Wrap to [-pi, pi]
        while turnError > math.pi:
            turnError -= 2 * math.pi
        while turnError < -math.pi:
            turnError += 2 * math.pi

        turnOutput = max(min(turnError * 0.8, 1.0), -1.0)

        self.driveMotor.set(driveOutput)
        self.turnMotor.set(turnOutput)

    def stop(self):
        self.driveMotor.set(0)
        self.turnMotor.set(0)