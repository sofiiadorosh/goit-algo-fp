def dynamic_programming(budget, calories, cost, quantity, name):
    K = [[0 for k in range(budget + 1)] for i in range(quantity + 1)]

    for i in range(quantity + 1):
        for k in range(budget + 1):
            if i == 0 or k == 0:
                K[i][k] = 0
            elif cost[i - 1] <= k:
                K[i][k] = max(calories[i - 1] + K[i - 1][k - cost[i - 1]], K[i - 1][k])
            else:
                K[i][k] = K[i - 1][k]

    chosen_items = []
    current_calories = K[quantity][budget]
    current_budget = budget

    for i in range(quantity, 0, -1):
        if current_calories <= 0:
            break
        if current_calories != K[i - 1][current_budget]:
            chosen_items.append(name[i - 1])
            current_calories -= calories[i - 1]
            current_budget -= cost[i - 1]

    return K[quantity][budget], chosen_items


items_dict = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}

sample_names = list(items_dict.keys())
sample_calories = [item["calories"] for item in items_dict.values()]
sample_cost = [item["cost"] for item in items_dict.values()]
sample_budget = 90
sample_quantity = len(sample_names)

total_calories, chosen_items = dynamic_programming(
    sample_budget, sample_calories, sample_cost, sample_quantity, sample_names
)

print(f"Total Calories: {total_calories}")
print(f"Items Chosen: {chosen_items}")