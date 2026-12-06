from pythia.damboard.damboard import DamBoard
from pythia.game.board_state import BoardState
from pythia.game.time_control import TimeControl


class Game:
    def __init__(self, board: DamBoard):
        self._board = board
        self._board_state: BoardState = BoardState.INIT
        self._time_control: TimeControl = TimeControl()

    @property
    def board(self) -> DamBoard:
        return self._board
