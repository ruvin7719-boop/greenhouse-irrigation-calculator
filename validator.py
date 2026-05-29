def validate_inputs(area, temperature, humidity):
    """
    Проверка корректности входных данных.
    """

    if area <= 0:
        raise ValueError("Площадь должна быть больше 0.")

    if temperature < -50 or temperature > 70:
        raise ValueError("Температура вне допустимого диапазона.")

    if humidity < 0 or humidity > 100:
        raise ValueError("Влажность должна быть от 0 до 100%.")