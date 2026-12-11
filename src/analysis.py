from load_data import load_data

data = load_data()

print("Количество строк:", len(data))

def total_sales(data):
    total = 0

    for row in data:
        total = total + row["Sales"]

    return total

print("Общая выручка:", round(total_sales(data), 2))