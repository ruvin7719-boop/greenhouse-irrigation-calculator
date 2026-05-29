from coefficients import CROPS


def calculate_irrigation(crop, area, temperature, humidity):
    """
    Расчёт объёма полива.

    Формула:
    water = area * (
        base_water +
        temperature * temp_factor +
        (100 - humidity) * humidity_factor
    )
    """

    if crop not in CROPS:
        raise ValueError("Неизвестная культура.")

    data = CROPS[crop]

    base = data["base_water"]
    temp_factor = data["temp_factor"]
    humidity_factor = data["humidity_factor"]

    result = area * (
        base +
        (temperature * temp_factor) +
        ((100 - humidity) * humidity_factor)
    )

    formula = (
        f"{area} × ("
        f"{base} + "
        f"{temperature}×{temp_factor} + "
        f"(100-{humidity})×{humidity_factor}"
        f")"
    )

    return round(result, 2), formula


def compare_crops(crop1, crop2, area, temperature, humidity):
    """
    Сравнение двух культур.
    """

    result1, _ = calculate_irrigation(
        crop1, area, temperature, humidity
    )

    result2, _ = calculate_irrigation(
        crop2, area, temperature, humidity
    )

    difference = round(abs(result1 - result2), 2)

    return result1, result2, difference