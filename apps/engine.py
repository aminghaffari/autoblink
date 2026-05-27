class VehicleState:
    def __init__(self):
        self.state = "IDLE"
        self.current_turn = None

    def process(self, distance: int, turn: str):

        if self.state == "IDLE":
            self.current_turn = turn
            self.state = "APPROACHING_TURN"

        elif distance <= 80 and self.state == "APPROACHING_TURN":
            self.state = "SIGNAL_ON"

        elif distance <= 20 and self.state == "SIGNAL_ON":
            self.state = "TURNING"

        elif distance <= 0:
            self.state = "COMPLETED"
            self.current_turn = None

        return {
            "state": self.state,
            "turn": self.current_turn
        }
