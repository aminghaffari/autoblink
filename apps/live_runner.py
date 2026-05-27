from gps_simulator import GPSSimulator
from engine import VehicleState

def run_live():
    gps = GPSSimulator()
    vehicle = VehicleState()

    print("🚗 AutoBlink LIVE SYSTEM STARTED")

    for event in gps.stream():

        result = vehicle.process(event["distance"], event["turn"])

        print(
            f"Distance: {event['distance']}m | "
            f"Turn: {event['turn']} | "
            f"State: {result['state']}"
        )

if __name__ == "__main__":
    run_live()
