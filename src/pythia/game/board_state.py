from enum import Enum


class BoardState(Enum):
    INIT = 0
    PLAYING = 1
    FINISHED = 2
    SETUP = 3
