#!/usr/bin/env python3
"""Script that generates a sample chart and saves it as an image."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# Generate data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = [4200, 4800, 5100, 4900, 5600, 6200,
           5800, 6500, 7000, 6800, 7200, 7800]
expenses = [3800, 4100, 4400, 4300, 4600, 4900,
            5000, 5200, 5400, 5100, 5500, 5700]
profit = [r - e for r, e in zip(revenue, expenses)]

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), gridspec_kw={"height_ratios": [2, 1]})
fig.suptitle("Company Financial Overview 2025", fontsize=16, fontweight="bold")

# Top chart: revenue and expenses as bar chart
x = np.arange(len(months))
width = 0.35
bars1 = ax1.bar(x - width / 2, revenue, width, label="Revenue", color="#2196F3")
bars2 = ax1.bar(x + width / 2, expenses, width, label="Expenses", color="#FF9800")
ax1.set_ylabel("Amount ($)")
ax1.set_xticks(x)
ax1.set_xticklabels(months)
ax1.legend()
ax1.set_ylim(0, 9000)
ax1.grid(axis="y", alpha=0.3)

# Bottom chart: profit as line chart with fill
ax2.plot(months, profit, marker="o", color="#4CAF50", linewidth=2, label="Profit")
ax2.fill_between(months, profit, alpha=0.3, color="#4CAF50")
ax2.set_ylabel("Profit ($)")
ax2.set_xlabel("Month")
ax2.legend()
ax2.grid(axis="y", alpha=0.3)

plt.tight_layout()

output_path = "chart_output.png"
fig.savefig(output_path, dpi=150)
print(f"Chart saved to {output_path}")
