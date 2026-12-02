import random


def read_temperature():
    return round(random.uniform(20, 40), 2)


def read_current():
    return round(random.uniform(0.5, 2.5), 2)


def read_vibration():
    return round(random.uniform(0.1, 1.5), 2)


if __name__ == "__main__":
    print(f"Temperature: {read_temperature()} °C")
    print(f"Current: {read_current()} A")
    print(f"Vibration: {read_vibration()} g")