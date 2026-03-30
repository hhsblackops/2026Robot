import math
import time
import rev
from navx import AHRS
import commands2
from constants import ClimbConstants

class LadderyLadderSubsytem(commands2.Subsystem):
    def __init__(self, can_id):
        super().__init__()

        # Motor
        self.motor = rev.SparkMax(ClimbConstants.climber_motor_id, rev.SparkMax.MotorType.kBrushless)

        # Built-in relative encoder on the NEO
        self.encoder = self.motor.getEncoder()

        # Built-in PID controller on the SPARK MAX
        self.pid = self.motor.getPIDController()

        # Basic setup
        self.motor.restoreFactoryDefaults()
        self.motor.setIdleMode(rev.CANSparkMax.IdleMode.kBrake)

        # PID values: these must be tuned on your robot
        self.pid.setP(0.1)
        self.pid.setI(0.0)
        self.pid.setD(0.0)
        self.pid.setFF(0.0)
        self.pid.setOutputRange(-0.5, 0.5)

        # Optional: zero the encoder at startup
        self.encoder.setPosition(0)

    def zero_position(self):
        self.encoder.setPosition(0)

    def go_to_rotations(self, rotations: float):
        """
        Move to an absolute encoder position in motor rotations.
        Example: 10 means go to position = 10 rotations from zero.
        """
        self.pid.setReference(rotations, rev.SparkMax.ControlType.kPosition)

    def move_by_rotations(self, delta_rotations: float):
        """
        Move relative to current position.
        Example: if current is 3.2 and delta is 2, target becomes 5.2.
        """
        target = self.encoder.getPosition() + delta_rotations
        self.go_to_rotations(target)

    def at_target(self, target: float, tolerance: float = 0.1) -> bool:
        return abs(self.encoder.getPosition() - target) <= tolerance

    def stop(self):
        self.motor.stopMotor()