import pandas as pd
from rapidfuzz import process, fuzz

# load excel
data = pd.read_excel('data_to_aggregate.xlsx',
                     na_values = ["n/a", ".", "NaN", "nan", "N/A"])

# clean column names
data.columns = data.columns.str.lower().str.strip()

# Convert to numeric, coerce errors to NaN
cols_to_numeric = ['unit_sales_per_quarter', 'price', 
                   'edmunds_consumer_ratings', 'num_consumer_ratings',
                   'ev_patents', 'hybrid_patents', 'both_patents',
                   'fuelcell_patents', 'ice_patents', 'total_patents',
                   'citations_evpatents', 'num_trademarks']

for col in cols_to_numeric:
    data[col] = pd.to_numeric(data[col], errors='coerce')

def weighted_avg(values, weights):
    total_weight = weights.sum()
    if total_weight == 0:
        return None
    return (values * weights).sum() / total_weight

# group by company, brand, year, powertrain, quarter--> when aggreating will take groups of these
groups = data.groupby(['company', 'brand', 'year', 'powertrain', 'quarter'])

# aggreegate the data
aggregated = groups.agg(
    sales_sum_aggr = ('unit_sales_per_quarter', 'sum'),
    # weighted average price?
    weighted_avg_price_aggr = ('price', 
                                    lambda x: weighted_avg(x, 
                                                           data.loc[x.index, 'unit_sales_per_quarter']) 
                                                           if x.notna().any() else None),
    
    weighted_avg_edmunds_consumer_ratings_aggr = ('edmunds_consumer_ratings', 
                                     lambda x: weighted_avg(x, 
                                                            data.loc[x.index, 'num_consumer_ratings']) 
                                                            if x.notna().any() else None),
    num_consumer_ratings_sum_aggr = ('num_consumer_ratings', 'sum')
).reset_index()

# for patents
groups_patents = data.groupby(['company', 'brand', 'year'])
aggregated_patents = groups_patents.agg(
    ev_patents_aggr = ('ev_patents', 'first'),
    hybrid_patents_aggr = ('hybrid_patents', 'first'),
    both_patents_aggr = ('both_patents', 'first'),
    fuelcell_patents_aggr = ('fuelcell_patents', 'first'),
    ice_patents_aggr = ('ice_patents', 'first'),
    total_patents_aggr = ('total_patents', 'first'),
    citations_aggr = ('citations_evpatents', 'first'),
    trademarks_aggr = ('num_trademarks', 'first')
).reset_index()

# merge patents data back to aggregated data
aggregated = pd.merge(aggregated, aggregated_patents, 
                      on=['company', 'brand', 'year'],
                        how='left')


aggregated.to_excel('aggregated_data_2008_2024.xlsx', index=False)

