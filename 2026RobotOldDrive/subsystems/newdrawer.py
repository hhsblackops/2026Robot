from rev import SparkMax, SparkMaxConfig, ClosedLoopConfig, SparkBase, ClosedLoopSlot, AlternateEncoderConfig, ResetMode, PersistMode
import commands2
from constants import IntakeConstants


class MySubsystem(commands2.Subsystem):
    def __init__(self):
        super().__init__()

        # Create the motor (change the ID and motor type to match yours)
        self.motor = SparkMax(IntakeConstants.ldrawer_id, SparkMax.MotorType.kBrushless)

        # Create and apply config
        config = SparkMaxConfig()

        # Tune these PID values for your mechanism
        config.closedLoop.pid(0.05, 0.0, 0.0)

        # Set soft limits if needed (optional but recommended)
        # config.softLimit.forwardSoftLimit(90).forwardSoftLimitEnabled(True)
        # config.softLimit.reverseSoftLimit(-90).reverseSoftLimitEnabled(True)

        self.motor.configure(
            config,
            ResetMode.kResetSafeParameters,
            PersistMode.kPersistParameters
        )

        # Get references to the encoder and closed loop controller
        self.encoder = self.motor.getEncoder()
        self.controller = self.motor.getClosedLoopController()

        self.degrees_per_rotation = IntakeConstants.degrees_per_rotation
        self.gear_ratio = IntakeConstants.launch_gear_ratio


    def degrees_to_rotations(self, degrees: float) -> float:
        return (degrees / self.degrees_per_rotation)
    
    def set_angle(self, degrees: float):
        rotations = self.degrees_to_rotations(degrees)
        self.controller.setReference(
            rotations,
            SparkBase.ControlType.kPosition,
            ClosedLoopSlot.kSlot0
        )

class RotateToAngle(commands2.Command):
    TOLERANCE_DEGREES = 2.0  # How close is "close enough"

    def __init__(self, subsystem: MySubsystem, target_degrees: float):
        super().__init__()
        self.subsystem = subsystem
        self.target = target_degrees
        self.addRequirements(subsystem)

    def initialize(self):
        print("Setting Angle to", self.target)
        self.subsystem.set_angle(self.target)

    def execute(self):
        pass  # PID runs on the SparkMax itself, nothing to do here

    def isFinished(self) -> bool:
        current_degrees = self.subsystem.encoder.getPosition() / self.subsystem.gear_ratio * 360.0
        return abs(current_degrees - self.target) < self.TOLERANCE_DEGREES

    def end(self, interrupted: bool):
        if interrupted:
            self.subsystem.motor.stopMotor()