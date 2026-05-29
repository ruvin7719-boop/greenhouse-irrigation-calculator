"""
Учебные коэффициенты полива.
НЕ являются профессиональными агрономическими нормами.
"""

CROPS = {
    "Томаты": {
        "base_water": 5.5,      # литров на м²
        "temp_factor": 0.12,
        "humidity_factor": 0.08
    },
    "Огурцы": {
        "base_water": 7.0,
        "temp_factor": 0.15,
        "humidity_factor": 0.10
    },
    "Перец": {
        "base_water": 4.8,
        "temp_factor": 0.10,
        "humidity_factor": 0.07
    }
}