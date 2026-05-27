import time

class GPSSimulator:
    def __init__(self):
        # مسیر واقعی‌تر (step-by-step approach)
        self.route = [
            {"distance": 200, "turn": "left"},
            {"distance": 150, "turn": "left"},
            {"distance": 100, "turn": "left"},
            {"distance": 70, "turn": "left"},
            {"distance": 40, "turn": "left"},
            {"distance": 15, "turn": "left"},
            {"distance": 0, "turn": "left"},
        ]

    def stream(self):
        for point in self.route:
            yield point
            time.sleep(1)  # شبیه GPS واقعی
