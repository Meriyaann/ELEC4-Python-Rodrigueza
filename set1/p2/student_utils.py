# Name: Marie Anthonette Rodrigueza | Section: IV-BSIT B | Activity: P2 | Date: 2026-12-05

def average(grades):
    return sum(grades) / len(grades) if grades else 0

 
def passed(grades, passing_mark=75):
    return average(grades) >= passing_mark


def highest(grades):
    return max(grades) if grades else 0


def lowest(grades):
    return min(grades) if grades else 0
