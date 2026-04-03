"""
import commands2
from commands2 import cmd


def auto_forward(drive, speed: float) -> None:
    drive.drive(speed, 0.0, 0.0, False)


def auto_backward(drive, speed: float) -> None:
    drive.drive(-speed, 0.0, 0.0, False)


def auto_strafe_left(drive, speed: float) -> None:
    drive.drive(0.0, speed, 0.0, False)


def auto_strafe_right(drive, speed: float) -> None:
    drive.drive(0.0, -speed, 0.0, False)


def auto_stop(drive) -> None:
    drive.drive(0.0, 0.0, 0.0, False)


def forward_distance_command(drive, speed: float = 0.5, distance: float = 1.0) -> commands2.Command:
    return (
        cmd.run(lambda: auto_forward(drive, speed), drive)
        .beforeStarting(lambda: drive.reset_encoders())
        .until(lambda: drive.get_average_drive_distance() >= distance)
        .finallyDo(lambda interrupted: auto_stop(drive))
    )


def backward_distance_command(drive, speed: float = 0.5, distance: float = 1.0) -> commands2.Command:
    return (
        cmd.run(lambda: auto_backward(drive, speed), drive)
        .beforeStarting(lambda: drive.reset_encoders())
        .until(lambda: drive.get_average_drive_distance() >= distance)
        .finallyDo(lambda interrupted: auto_stop(drive))
    )


def strafe_left_distance_command(drive, speed: float = 0.5, distance: float = 1.0) -> commands2.Command:
    return (
        cmd.run(lambda: auto_strafe_left(drive, speed), drive)
        .beforeStarting(lambda: drive.reset_encoders())
        .until(lambda: drive.get_average_drive_distance() >= distance)
        .finallyDo(lambda interrupted: auto_stop(drive))
    )


def strafe_right_distance_command(drive, speed: float = 0.5, distance: float = 1.0) -> commands2.Command:
    return (
        cmd.run(lambda: auto_strafe_right(drive, speed), drive)
        .beforeStarting(lambda: drive.reset_encoders())
        .until(lambda: drive.get_average_drive_distance() >= distance)
        .finallyDo(lambda interrupted: auto_stop(drive))
    )

class testing_autonomou(auto_forward, auto_backward, auto_strafe_left, auto_strafe_right, auto_stop):
    auto_forward()
"""