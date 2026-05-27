class VehicleState:
    def __init__(self):
        self.state = "IDLE"
        self.current_turn = None

    def update(self, distance: int, turn: str):

        if turn not in ["left", "right"]:
            return self.state

        # 1. شروع
        if self.state == "IDLE":
            self.current_turn = turn
            self.state = "APPROACHING_TURN"

        # 2. نزدیک شدن
        if distance <= 80 and self.state == "APPROACHING_TURN":
            self.state = "SIGNAL_ON"

        # 3. شروع پیچ
        if distance <= 20 and self.state == "SIGNAL_ON":
            self.state = "TURNING"

        # 4. پایان (فرض ساده)
        if distance <= 0:
            self.state = "COMPLETED"
            self.current_turn = None

        return self.state
