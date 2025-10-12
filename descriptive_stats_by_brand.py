import pandas as pd

old_data = pd.read_excel('data_to_aggregate.xlsx')

# descriptive stats by brand
# we need, by brand:
# number of ICE, EV, PHV, HV models

# dictionary of dictionaries
brand_powertrain_counts = {}

# iterate through excel
for index, row in old_data.iterrows():
    brand = row['brand']
    powertrain = row['powertrain'] 
    
    if brand not in brand_powertrain_counts:
        brand_powertrain_counts[brand] = {'ice': 0, 'ev': 0, 'phv': 0, 'hv': 0}
    
    if powertrain in brand_powertrain_counts[brand]:
        brand_powertrain_counts[brand][powertrain] += 1
    else:
        brand_powertrain_counts[brand][powertrain] = 1

# convert to dataframe
df = pd.DataFrame(brand_powertrain_counts).T.fillna(0).astype(int)

# save to excel
# df.to_excel('brand_powertrain_counts.xlsx')

# also create a summary table
summary = df.describe()

