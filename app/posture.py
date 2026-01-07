def is_unsafe_posture(x1, y1, x2, y2):
    """
    Determines unsafe posture using bounding box shape.
    """

    height = y2 - y1
    width = x2 - x1

    aspect_ratio = height / (width + 1e-5)

    # If person is bent or crouching → box becomes shorter & wider
    if aspect_ratio < 1.2:
        return True

    return False
