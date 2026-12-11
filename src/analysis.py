from load_data import load_data


def total_sales(data):
    total = 0

    for row in data:
        total += row["Sales"]

    return total


def category_sales(data):
    categories = {}

    for row in data:
        category = row["Category"]

        if category not in categories:
            categories[category] = 0

        categories[category] += row["Sales"]

    return categories


data = load_data()

print("Количество строк:", len(data))

total = total_sales(data)
print("Общая выручка:", round(total, 2))

average = total / len(data)
print("Средняя выручка:", round(average, 2))

categories = category_sales(data)

print("Выручка по категориям:")

for category in categories:
    print(category, round(categories[category], 2))

top_category = max(categories, key=categories.get)
print("Категория с наибольшей выручкой:", top_category)