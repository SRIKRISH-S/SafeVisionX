import math

# Define danger radius (pixels)
DANGER_RADIUS = 150

def calculate_risk(human_center, machine_center):
    distance = math.dist(human_center, machine_center)

    if distance > DANGER_RADIUS:
        risk = 0
    else:
        risk = int(100 * (1 - distance / DANGER_RADIUS))

    return distance, risk
