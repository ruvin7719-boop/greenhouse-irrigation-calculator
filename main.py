import tkinter as tk
from tkinter import ttk, messagebox

from coefficients import CROPS
from calculator import calculate_irrigation, compare_crops
from validator import validate_inputs
from history_manager import HistoryManager
from exporter import export_to_csv, export_to_json


history_manager = HistoryManager()


def calculate():
    try:
        crop = crop_var.get()
        area = float(area_entry.get())
        temperature = float(temp_entry.get())
        humidity = float(humidity_entry.get())

        validate_inputs(area, temperature, humidity)

        result, formula = calculate_irrigation(
            crop,
            area,
            temperature,
            humidity
        )

        result_label.config(
            text=(
                f"Объём полива: {result} л\n\n"
                f"Формула:\n{formula}\n\n"
                f"⚠ Учебная модель.\n"
                f"Не является профессиональной агрономической рекомендацией."
            )
        )

        record = {
            "crop": crop,
            "area": area,
            "temperature": temperature,
            "humidity": humidity,
            "result": result
        }

        history_manager.add_record(record)

        update_history()

    except ValueError as e:
        messagebox.showerror("Ошибка", str(e))


def compare():
    try:
        crop1 = crop_var.get()
        crop2 = compare_var.get()

        area = float(area_entry.get())
        temperature = float(temp_entry.get())
        humidity = float(humidity_entry.get())

        validate_inputs(area, temperature, humidity)

        r1, r2, diff = compare_crops(
            crop1,
            crop2,
            area,
            temperature,
            humidity
        )

        compare_label.config(
            text=(
                f"{crop1}: {r1} л\n"
                f"{crop2}: {r2} л\n"
                f"Разница: {diff} л"
            )
        )

    except ValueError as e:
        messagebox.showerror("Ошибка", str(e))


def update_history():
    history_box.delete(0, tk.END)

    for item in history_manager.get_history():
        history_box.insert(
            tk.END,
            (
                f"{item['crop']} | "
                f"{item['result']} л | "
                f"{item['temperature']}°C | "
                f"{item['humidity']}%"
            )
        )


def export_csv():
    path = export_to_csv(history_manager.get_history())
    messagebox.showinfo("Экспорт", f"CSV сохранён:\n{path}")


def export_json():
    path = export_to_json(history_manager.get_history())
    messagebox.showinfo("Экспорт", f"JSON сохранён:\n{path}")


root = tk.Tk()
root.title("Калькулятор полива теплицы")
root.geometry("650x700")


title = tk.Label(
    root,
    text="Калькулятор полива теплицы",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)


# Выбор культуры
tk.Label(root, text="Культура").pack()

crop_var = tk.StringVar(value="Томаты")

crop_menu = ttk.Combobox(
    root,
    textvariable=crop_var,
    values=list(CROPS.keys()),
    state="readonly"
)

crop_menu.pack(pady=5)


# Вторая культура для сравнения
tk.Label(root, text="Сравнить с").pack()

compare_var = tk.StringVar(value="Огурцы")

compare_menu = ttk.Combobox(
    root,
    textvariable=compare_var,
    values=list(CROPS.keys()),
    state="readonly"
)

compare_menu.pack(pady=5)


# Площадь
tk.Label(root, text="Площадь (м²)").pack()

area_entry = tk.Entry(root)
area_entry.pack()


# Температура
tk.Label(root, text="Температура (°C)").pack()

temp_entry = tk.Entry(root)
temp_entry.pack()


# Влажность
tk.Label(root, text="Влажность почвы (%)").pack()

humidity_entry = tk.Entry(root)
humidity_entry.pack()


# Кнопки
tk.Button(
    root,
    text="Рассчитать",
    command=calculate
).pack(pady=10)

tk.Button(
    root,
    text="Сравнить культуры",
    command=compare
).pack(pady=5)


# Результат
result_label = tk.Label(
    root,
    text="",
    justify="left",
    fg="blue"
)

result_label.pack(pady=10)


# Сравнение
compare_label = tk.Label(
    root,
    text="",
    fg="green"
)

compare_label.pack(pady=10)


# История
tk.Label(
    root,
    text="История последних расчётов"
).pack()

history_box = tk.Listbox(root, width=80, height=8)

history_box.pack(pady=5)


# Экспорт
tk.Button(
    root,
    text="Экспорт CSV",
    command=export_csv
).pack(pady=5)

tk.Button(
    root,
    text="Экспорт JSON",
    command=export_json
).pack(pady=5)


root.mainloop()