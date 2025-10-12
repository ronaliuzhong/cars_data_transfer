from data_aggregation import aggregated

# Overall summary
aggregated.describe()

# Per company or brand
aggregated.groupby('company')['sales_sum_aggr'].describe()

# Correlation between sales and price
aggregated[['sales_sum_aggr', 'weighted_avg_price_aggr']].corr()

import pandas as pd
import matplotlib.pyplot as plt

# Example: descriptive stats from your data
summary = aggregated.describe()

# Create figure and axis
fig, ax = plt.subplots(figsize=(12, 5))  # adjust size as needed
ax.axis('off')  # hide axes

# Create the table and add it to the plot
table = ax.table(
    cellText=summary.round(2).values,
    colLabels=summary.columns,
    rowLabels=summary.index,
    loc='center'
)

table.auto_set_font_size(False)
table.set_fontsize(10)
table.scale(1.2, 1.2)  # scale table size

# Save as PNG
plt.savefig("descriptive_stats.png", bbox_inches='tight', dpi=300)
plt.close()

print("Descriptive stats saved as descriptive_stats.png")
