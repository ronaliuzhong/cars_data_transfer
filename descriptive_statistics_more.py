import matplotlib.pyplot as plt
import pandas as pd


# plt.plot([1, 2, 3], [4, 5, 6])
# plt.title("Test Plot")
# plt.show()

# set up the data
data = pd.read_excel('aggregated_data_2008_2024.xlsx')

numerical_columns = [
    'sales_sum_aggr',
    'weighted_avg_price_aggr',
    'weighted_avg_edmunds_consumer_ratings_aggr',
    'num_consumer_ratings_sum_aggr',
    'ev_patents_aggr',
    'hybrid_patents_aggr',
    'both_patents_aggr',
    'fuelcell_patents_aggr',
    'ice_patents_aggr',
    'total_patents_aggr',
    'citations_aggr',
    'trademarks_aggr'
]

categorical_columns = ['company', 'brand', 'year', 'powertrain', 'quarter']


# what descriptive stats should i use?
# Basic descriptive statistics
numerical_stats = data[numerical_columns].describe().T

# Add median
numerical_stats['median'] = data[numerical_columns].median()

# Reorder columns
numerical_stats = numerical_stats[['count', 'mean', 'std', 'min', 'median', 'max']]

# categorical_stats = data[categorical_columns].nunique().to_frame(name='unique_values')

import matplotlib.pyplot as plt
import pandas as pd

numerical_stats_reset = numerical_stats.reset_index()
numerical_stats_reset.columns.values[0] = 'Metric'  # Rename the first column

# Combine stats (assuming you've already created numerical_stats and categorical_stats)
combined_stats = pd.concat([numerical_stats], axis=0)




# Plot the table
fig, ax = plt.subplots(figsize=(12, 6))
ax.axis('off')
table = ax.table(cellText=combined_stats.round(2).values,
                 rowLabels=combined_stats.index,
                 colLabels=combined_stats.columns,
                 cellLoc='center',
                 loc='center')
table.scale(1, 1.5)
plt.title('Descriptive Statistics Table', fontsize=14)

# Save as image
plt.savefig('descriptive_statistics_table.png')
plt.show()