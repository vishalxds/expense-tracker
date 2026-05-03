import csv

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    description = input("Enter description: ")

    with open("data.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense added successfully!")


def view_expenses():
    with open("data.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header row

        for row in reader:
           print(f"Date: {row[0]}, Category: {row[1]}, Amount: {row[2]}, Desc: {row[3]}")



def analyze_expenses():
    import csv

    total = 0
    category_data = {}

    with open("data.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = float(row["amount"])
            category = row["category"]

            total += amount

            if category in category_data:
                category_data[category] += amount
            else:
                category_data[category] = amount

    print("\nTotal Spending:", total)

    print("\nSpending by Category:")
    for cat, amt in category_data.items():
        print(f"{cat}: {amt}")

    # Find highest spending category
    max_category = max(category_data, key=category_data.get)
    print(f"\nYou spent the most on: {max_category}")

