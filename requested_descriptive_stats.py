import pandas as pd
import matplotlib.pyplot as plt
from pandas.plotting import table

aggr_powertrain = pd.read_excel('aggregated_by_powertrain.xlsx', engine='openpyxl')

# remove indexing column
aggr_powertrain = aggr_powertrain.iloc[:, 1:]

# Create a figure and axis
fig, ax = plt.subplots(figsize=(12, len(aggr_powertrain) * 0.5 + 1))
ax.axis('off')  # Hide axes

# Create a table from the DataFrame
tbl = table(ax, aggr_powertrain, loc='center', cellLoc='center')
tbl.auto_set_font_size(False)
tbl.set_fontsize(10)
tbl.scale(1.2, 1.2)

# Save the figure as an image
plt.savefig('data_per_powertrain.png', bbox_inches='tight')


aggr_year_powertrain = pd.read_excel('aggregated_by_year_powertrain.xlsx')
aggr_year_powertrain = aggr_year_powertrain.iloc[:, 1:]
# Create a figure and axis
fig, ax = plt.subplots(figsize=(12, len(aggr_year_powertrain) * 0.5 + 1))
ax.axis('off')  # Hide axes

# Create a table from the DataFrame
tbl = table(ax, aggr_year_powertrain, loc='center', cellLoc='center')
tbl.auto_set_font_size(False)
tbl.set_fontsize(10)
tbl.scale(1.2, 1.2)
plt.savefig('data_per_year_powertrain.png', bbox_inches='tight')


#brand powertrain counts image
brand_powertrain_counts = pd.read_excel('brand_powertrain_counts.xlsx', engine='openpyxl')
brand_powertrain_counts = brand_powertrain_counts.iloc[:, 1:]
# Create a figure and axis
fig, ax = plt.subplots(figsize=(12, len(brand_powertrain_counts) * 0.5 + 1))
ax.axis('off')  # Hide axes

# Create a table from the DataFrame
tbl = table(ax, brand_powertrain_counts, loc='center', cellLoc='center')
tbl.auto_set_font_size(False)
tbl.set_fontsize(10)
tbl.scale(1.2, 1.2)

# Save the figure as an image
plt.savefig('brand_powertrain_counts.png', bbox_inches='tight')
