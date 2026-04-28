import random
import pandas as pd
import matplotlib.pyplot as plt

def monte_carlo_simulation(num_rolls=100000):
    sums_counts = {i: 0 for i in range(2, 13)}

    for _ in range(num_rolls):
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        total = die1 + die2
        sums_counts[total] += 1

    probabilities = {s: (count / num_rolls) * 100 for s, count in sums_counts.items()}
    return probabilities

theoretical_probs = {
    2: 2.78, 3: 5.56, 4: 8.33, 5: 11.11, 6: 13.89, 7: 16.67,
    8: 13.89, 9: 11.11, 10: 8.33, 11: 5.56, 12: 2.78
}

num_rolls = 100000
mc_results = monte_carlo_simulation(num_rolls)

df = pd.DataFrame({
    'Sum': list(mc_results.keys()),
    'Monte Carlo (%)': [round(mc_results[s], 2) for s in mc_results],
    'Theoretical (%)': [theoretical_probs[s] for s in mc_results]
})
df['Difference (%)'] = abs(df['Monte Carlo (%)'] - df['Theoretical (%)']).round(2)

print(f"Simulation Results ({num_rolls} rolls):")
print(df.to_string(index=False))

plt.figure(figsize=(10, 6))
plt.bar(df['Sum'], df['Monte Carlo (%)'], alpha=0.6, label='Monte Carlo', color='skyblue')
plt.plot(df['Sum'], df['Theoretical (%)'], color='red', marker='o', linestyle='dashed', label='Theoretical')
plt.xlabel('Sum of Dice')
plt.ylabel('Probability (%)')
plt.title('Monte Carlo Simulation vs. Theoretical Probability')
plt.xticks(range(2, 13))
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()