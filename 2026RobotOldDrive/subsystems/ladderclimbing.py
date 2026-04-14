'''
import rev
import commands2
import constants

class MotorSubsystem(commands2.Subsystem):
    def __init__(self):
        super().__init__()
        # Initialize the motor
        self.motor = rev.SparkMax(constants.ClimbConstants.climber_motor_id, rev.SparkMax.MotorType.kBrushless)
        self.encoder = self.motor.getEncoder()

        # Create and configure the motor configuration
        motor_config = rev.SparkMaxConfig()
        motor_config.closedLoop.pidf(0.1, 0.0, 0.0, 0.0)  # Set PID values

        # Apply the configuration to the motor
        self.motor.configure(motor_config)

        # Optional: Reset encoder position to 0 at startup
        self.encoder.setPosition(0)

    def spin_to_rotations(self, rotations: float):
        """
        Spin the motor to a specific number of rotations without using setReference.
        :param rotations: Target position in rotations.
        """
        # Proportional control constant (tune this value as needed)
        kP = 0.1

        # Calculate the error (difference between target and current position)
        current_position = self.encoder.getPosition()
        error = rotations - current_position

        # Calculate the motor output based on the error
        motor_output = kP * error

        # Clamp the motor output to the range [-1.0, 1.0]
        motor_output = max(min(motor_output, 1.0), -1.0)

        # Set the motor output
        self.motor.set(motor_output)

    def stop_motor(self):
        """Stop the motor."""
        self.motor.stopMotor()

    def get_position(self) -> float:
        """Get the current position of the motor in rotations."""
        return self.encoder.getPosition()
    
class SpinMotorCommand(commands2.Command):
    def __init__(self, motor_subsystem: MotorSubsystem, rotations: float):
        super().__init__()
        self.motor_subsystem = motor_subsystem
        self.rotations = rotations
        self.addRequirements(motor_subsystem)

    def initialize(self):
        self.motor_subsystem.spin_to_rotations(self.rotations)

    def end(self, interrupted: bool):
        self.motor_subsystem.stop_motor()

    def isFinished(self) -> bool:
        # Check if the motor has reached the target position
        current_position = self.motor_subsystem.get_position()
        return abs(current_position - self.rotations) < 0.1  # Tolerance of 0.1 rotations
'''