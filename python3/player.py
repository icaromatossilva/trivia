from dataclasses import dataclass

@dataclass
class Player:

    name: str
    position: int = 0
    coins: int = 0
    in_penalty_box: bool = False

    BOARD_SIZE = 12
    COINS_TO_WIN = 6

    def move(self, steps: int) -> None:
        """Avança o jogador e dá a volta no tabuleiro."""
        self.position = (self.position + steps) % self.BOARD_SIZE

    def add_coin(self) -> None:
        self.coins += 1

    def send_to_penalty_box(self) -> None:
        self.in_penalty_box = True

    def has_won(self) -> bool:
        return self.coins == self.COINS_TO_WIN
