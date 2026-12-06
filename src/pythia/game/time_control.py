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
            raise ValueError(f"time_limit must be non-negative, got {self.time_limit}")
        if self.move_num < 1:
            raise ValueError(f"move_num must be at least 1, got {self.move_num}")
        if self.increment < 0:
            raise ValueError(f"increment must be non-negative, got {self.increment}")

    def new(
        self,
        time_limit: int | None = None,
        move_num: int | None = None,
        increment: int | None = None,
    ) -> "TimeControl":
        """Return a new TimeControl instance with updated values."""
        return TimeControl(
            time_limit=self.time_limit if time_limit is None else time_limit,
            move_num=self.move_num if move_num is None else move_num,
            increment=self.increment if increment is None else increment,
        )
