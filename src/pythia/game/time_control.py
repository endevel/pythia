from dataclasses import dataclass


@dataclass(frozen=True)
class TimeControl:
    """Represents the time control for a game."""

    time_limit: int = 1  # Total time limit in seconds
    move_num: int = 1  # Number of moves to be made within the time limit
    increment: int = 0  # Increment in seconds added after each move

    def __post_init__(self) -> None:
        """Validate the time control values."""
        if self.time_limit < 0:
            raise ValueError(
                f"time_limit must be non-negative, got {self.time_limit}"
            )
        if self.move_num < 1:
            raise ValueError(f"move_num must be at least 1, got {self.move_num}")
        if self.increment < 0:
            raise ValueError(
                f"increment must be non-negative, got {self.increment}"
            )
