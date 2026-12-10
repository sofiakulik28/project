import csv

def load_data():
    data = []

    with open("data/source.csv", encoding="cp1252") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["Sales"] = float(row["Sales"])
            row["Quantity"] = int(row["Quantity"])
            data.append(row)

    return data