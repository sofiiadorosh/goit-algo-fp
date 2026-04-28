class Item:
    def __init__(self, name, cost, calories):
        self.name = name
        self.cost = cost
        self.calories = calories
        self.ratio = calories / cost


def greedy_algorithm(items, budget):
    items.sort(key=lambda x: x.ratio, reverse=True)

    total_calories = 0
    chosen_items = []

    for item in items:
        if budget >= item.cost:
            budget -= item.cost
            total_calories += item.calories
            chosen_items.append(item.name)

    return total_calories, chosen_items


items_dict = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

sample_items = [
    Item(name, content["cost"], content["calories"])
    for name, content in items_dict.items()
]
sample_budget = 90

total_calories, chosen_items = greedy_algorithm(sample_items, sample_budget)

print(f"Total Calories: {total_calories}")
print(f"Items Chosen: {chosen_items}")