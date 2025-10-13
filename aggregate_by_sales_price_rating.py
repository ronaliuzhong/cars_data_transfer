import pandas as pd
from data_aggregation import weighted_avg
from data_aggregation import cols_to_numeric

# we need aggregated sales, rating, price by ICE, EV, PHV, HV
# so we need to aggregate descriptive stats by powertrain

data = pd.read_excel('data_to_aggregate.xlsx',
                     na_values = ["n/a", ".", "NaN", "nan", "N/A"])
for col in cols_to_numeric:
    data[col] = pd.to_numeric(data[col], errors='coerce')


# Define which powertrain types you want to keep
powertrains_to_keep = ['ev', 'phv', 'hv', 'ice']

# Filter the DataFrame
data = data[data['powertrain'].isin(powertrains_to_keep)]


'''
sales = {}
ratings = {}
price = {}

for index, row in data.iterrows():
    powertrain = row['powertrain']
    
    if powertrain not in sales:
        sales[powertrain] = 0
        ratings[powertrain] = 0
        price[powertrain] = 0
    
    sales[powertrain] += row['sales_sum_aggr']
    ratings[powertrain].weighted_avg(row['weighted_avg_edmunds_consumer_ratings_aggr'], row['num_consumer_ratings_sum_aggr'])
    price[powertrain].append((row['weighted_avg_price_aggr'], row['sales_sum_aggr']))
'''


# group by year, powertrain
groups = data.groupby(['year', 'powertrain'])

# aggreegate the data
aggregated = groups.agg(
    sales_sum = ('unit_sales_per_quarter', 'sum'),
    # weighted average price?
    weighted_avg_price = ('price', 
                                    lambda x: weighted_avg(x, 
                                                           data.loc[x.index, 'unit_sales_per_quarter']) 
                                                           if x.notna().any() else None),
    
    weighted_avg_ratings = ('edmunds_consumer_ratings', 
                                     lambda x: weighted_avg(x, 
                                                            data.loc[x.index, 'num_consumer_ratings']) 
                                                            if x.notna().any() else None),
    num_ratings_sum = ('num_consumer_ratings', 'sum')
).reset_index()

aggregated = aggregated.round(2)

aggregated.to_excel('aggregated_by_year_powertrain.xlsx')

groups = data.groupby(['powertrain'])
# aggreegate the data
aggregated = groups.agg(
    sales_sum = ('unit_sales_per_quarter', 'sum'),
    # weighted average price?
    weighted_avg_price = ('price', 
                                    lambda x: weighted_avg(x, 
                                                           data.loc[x.index, 'unit_sales_per_quarter']) 
                                                           if x.notna().any() else None),
    
    weighted_avg_ratings = ('edmunds_consumer_ratings', 
                                     lambda x: weighted_avg(x, 
                                                            data.loc[x.index, 'num_consumer_ratings']) 
                                                            if x.notna().any() else None),
    num_ratings_sum = ('num_consumer_ratings', 'sum')
).reset_index()

aggregated = aggregated.round(2)

aggregated.to_excel('aggregated_by_powertrain.xlsx')
