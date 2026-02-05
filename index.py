def sort(width, height, length, mass):
    bulky = width * height * length >= 1000000 or max(width, height, length) >= 150
    heavy = mass >= 20
    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"
