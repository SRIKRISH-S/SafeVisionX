# Define restricted zones (x1, y1, x2, y2)
RESTRICTED_ZONES = [
    (200, 150, 440, 360)  # example zone
]

def is_inside_zone(point, zone):
    x, y = point
    x1, y1, x2, y2 = zone
    return x1 <= x <= x2 and y1 <= y <= y2
