from rev import SparkMax, SparkMaxConfig, SparkBase, ResetMode, PersistMode
import commands2
from constants import IntakeConstants


class MySubsystem(commands2.Subsystem):
    def __init__(self):
        super().__init__()

        # Create the motors (change the IDs to match your setup)
        self.motor_left = SparkMax(IntakeConstants.newdrawer_motor_id, SparkMax.MotorType.kBrushless)
        self.motor_right = SparkMax(IntakeConstants.newdrawer_motor_id_2, SparkMax.MotorType.kBrushless)

        # Create and apply configuration for both motors
        config = SparkMaxConfig()
        config.closedLoop.pid(0.05, 0.0, 1.0)  # Tune these PID values for your mechanism
        self.motor_left.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters)
        self.motor_right.configure(config, ResetMode.kResetSafeParameters, PersistMode.kPersistParameters)

        # Get references to the encoders and closed-loop controllers
        self.encoder_left = self.motor_left.getEncoder()
        self.encoder_right = self.motor_right.getEncoder()
        self.controller_left = self.motor_left.getClosedLoopController()
        self.controller_right = self.motor_right.getClosedLoopController()

        # Reset encoder positions to 0 at startup
        self.encoder_left.setPosition(0)
        self.encoder_right.setPosition(0)

    def spin_to_rotations(self, rotations: float):
        """
        Spin both motors to a specific number of rotations.
        :param rotations: Target position in rotations.
        """
        # Set the target position for both motors
        self.controller_left.setReference(rotations, SparkBase.ControlType.kPosition)
        self.controller_right.setReference(-rotations, SparkBase.ControlType.kPosition)

    def stop_motors(self):
        """Stop both motors."""
        self.motor_left.stopMotor()
        self.motor_right.stopMotor()

    def get_positions(self) -> tuple[float, float]:
        """
        Get the current positions of both motors in rotations.
        :return: A tuple containing the positions of the left and right motors.
        """
        return self.encoder_left.getPosition(), self.encoder_right.getPosition()
    

class SpinMotorsCommand(commands2.Command):
    def __init__(self, subsystem: MySubsystem, rotations: float):
        super().__init__()
        self.subsystem = subsystem
        self.rotations = rotations
        self.addRequirements(subsystem)

    def initialize(self):
        print(f"Spinning motors to {self.rotations} rotations")
        self.subsystem.spin_to_rotations(self.rotations)

    def end(self, interrupted: bool):
        print("Stopping motors")
        self.subsystem.stop_motors()

    def isFinished(self) -> bool:
        # Check if both motors have reached the target position
        left_position, right_position = self.subsystem.get_positions()
        return (
            abs(left_position - self.rotations) < 0.1 and
            abs(right_position - self.rotations) < 0.1
        )