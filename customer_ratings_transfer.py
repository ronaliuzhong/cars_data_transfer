# installed rapidfuzz and pandas

import pandas as pd
from rapidfuzz import process, fuzz

#transfering 2022-2024 customer ratings

ratings_file = 'ratings.xlsx'
target_file = 'target.xlsx'

df_ratings = pd.read_excel(ratings_file)
df_target = pd.read_excel(target_file)

def normalize_columns(df):
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(" ", "_")
                  .str.replace("/", "_")
    )
    return df

df_ratings = normalize_columns(df_ratings)
df_target = normalize_columns(df_target)


# print("Columns in ratings file:", df_ratings.columns.tolist())
# print("Columns in target file:", df_target.columns.tolist())

def clean(s):
    return (
        str(s).lower()
        .strip()
        .replace("-", " ")
        .replace(".", "")
        .replace(",", "")
    )

df_ratings = df_ratings[["brand", "model", "year", "powertrain", "quarter", "edmunds_consumer_ratings", "num_consumer_ratings"]]
df_ratings = df_ratings.copy()

for df in [df_ratings, df_target]:
    df["brand"] = df["brand"].apply(clean)
    df["model"] = df["model"].apply(clean)
    df["powertrain"] = df["powertrain"].apply(clean)

# Exact matches
merged = df_target.merge(
    df_ratings,
    on=["brand", "model", "year", "powertrain", "quarter"],
    how="left",
    suffixes=("", "_src")
)
def print_matched_info(data, column_name):
    # Count how many matched exactly
    matched_count = data[column_name].notna().sum()
    unmatched_count = data[column_name].isna().sum()

    print(f"Exact matches found ({column_name}): {matched_count}")
    print(f"Still unmatched ({column_name}): {unmatched_count}")

print_matched_info(merged, "edmunds_consumer_ratings")

# merged.to_excel('merged_with_exact_ratings.xlsx', index=False)

'''
# fuzzy matching
unmatched = merged[merged["edmunds_consumer_ratings"].isna()].copy()

def get_best_match(row, candidates):
    choices = candidates["model"].tolist()
    if not choices:
        return None, None
    result = process.extractOne(
        row["model"],
        choices,
        scorer=fuzz.WRatio,
        score_cutoff=85
    )
    if result:
        match, score, idx = result
        return match, score
    return None, None

# Apply fuzzy matching group by brand/year/powertrain
results = []

for (brand, year, powertrain), group in unmatched.groupby(["brand", "year", "powertrain"]):
    # Only consider candidates with the same brand, year, and powertrain
    candidates = df_ratings[
        (df_ratings["brand"] == brand) &
        (df_ratings["year"] == year) &
        (df_ratings["powertrain"] == powertrain)
    ]
    # Apply fuzzy matching to each row
    group[["matched_model", "match_score"]] = group.apply(
        lambda r: pd.Series(get_best_match(r, candidates)), axis=1
    )
    results.append(group)

# Concatenate all fuzzy-matched groups
if results:
    fuzzy_matched = pd.concat(results)
    
    # Count how many rows actually got a match
    matched_fuzzy_count = fuzzy_matched["matched_model"].notna().sum()
    print(f"Fuzzy matches found: {matched_fuzzy_count} / {len(fuzzy_matched)}")

    # Merge fuzzy matches with ratings
    fuzzy_join = fuzzy_matched.merge(
        df_ratings,
        left_on=["brand", "matched_model", "year", "powertrain"],
        right_on=["brand", "model", "year", "powertrain"],
        how="left",
        suffixes=("", "_src")
    )

    filled_after_fuzzy = fuzzy_join["edmunds_consumer_ratings"].notna().sum()
    print(f"Rows that received ratings from fuzzy match: {filled_after_fuzzy}")


    # Combine exact matches with fuzzy matches
    final = pd.concat([
        merged[~merged.index.isin(unmatched.index)],  # keep exact matches
        fuzzy_join
    ])
else:
    # No fuzzy matches, keep original merged
    final = merged.copy()

print_matched_info(final)
'''

# fuzzy matching did not increase the number of matches
# so im commenting it out for now

# final.to_excel("merged_with_ratings.xlsx", index=False)
# this one has the same amount of matches but way way more unmatched


# transfering 2004-2021 customer ratings

old_data = "old_data.xlsx"
df_old = pd.read_excel(old_data)
df_old = normalize_columns(df_old)
# print("Columns in old data file:", df_old.columns.tolist())

# map to the use in the target file
powertrain_map = {
    "gasoline/diesel": "ice",
    "gas": "ice",
    "hybrid": "hv",
    "plug in hybrid": "phv",
    "electric": "ev",
    "fuel cell": "fcv",
    "mild hybrid": "mhv" #i don't see in mild hybrids in the old data
}

df_old["brand"] = df_old["brand"].apply(clean)
df_old["model"] = df_old["model"].apply(clean)
df_old["powertrain"] = df_old["powertrain"].apply(clean)
df_old["powertrain"] = df_old["powertrain"].map(powertrain_map).fillna(df_old["powertrain"])


df_old_cr = df_old[["brand", "model", "year", "powertrain", "edmunds_consumer_ratings", "num_consumer_ratings"]]
df_old_cr = df_old_cr.copy()

merged = merged.merge(
    df_old_cr,
    on=["brand", "model", "year", "powertrain"],
    how="left",
    suffixes=("", "_new")
)

merged["edmunds_consumer_ratings"] = (merged["edmunds_consumer_ratings"].fillna(merged["edmunds_consumer_ratings_new"])
                                      .infer_objects(copy=False))
merged.drop(columns=["edmunds_consumer_ratings_new"], inplace=True)

merged["num_consumer_ratings"] = (merged["num_consumer_ratings"].fillna(merged["num_consumer_ratings_new"])
                                  .infer_objects(copy=False))
merged.drop(columns=["num_consumer_ratings_new"], inplace=True)

print_matched_info(merged, "edmunds_consumer_ratings")
# merged.to_excel("exact_merged_with_all_ratings_v3.xlsx", index=False)

# print(df_old.columns.tolist())

df_old_patent = df_old[["brand", 
                        "year", 
                        "ev_patents",
                        "hybrid_patents",
                        "both_patents",
                        "fuelcell_patents",
                        "ice_patents",
                        "total_patents",
                        "citations_evpatents",
                        "num_trademarks"]]

df_old_patent = df_old_patent.copy()
df_old_patent["brand"] = df_old_patent["brand"].apply(clean)

'''
# i shouldn't clean numeric data
df_old_patent["ev_patents"] = df_old_patent["ev_patents"].apply(clean)
df_old_patent["hybrid_patents"] = df_old_patent["hybrid_patents"].apply(clean)
df_old_patent["both_patents"] = df_old_patent["both_patents"].apply(clean)
df_old_patent["fuelcell_patents"] = df_old_patent["fuelcell_patents"].apply(clean)
df_old_patent["ice_patents"] = df_old_patent["ice_patents"].apply(clean)
df_old_patent["total_patents"] = df_old_patent["total_patents"].apply(clean)
df_old_patent["citations_evpatents"] = df_old_patent["citations_evpatents"].apply(clean)
df_old_patent["num_trademarks"] = df_old_patent["num_trademarks"].apply(clean)
'''

merged = merged.merge(
    df_old_patent,
    on = ["brand", "year"],
    how = "left",
    suffixes=("", "_src")
)

print_matched_info(merged, "total_patents")

patent_new_file = 'new_patent.xlsx'
patent_new = pd.read_excel(patent_new_file)
patent_new = normalize_columns(patent_new)
df_new_patent = patent_new[["brand",
                            "year",
                            "ev_patents",
                            "hybrid_patents",
                            "both_patents",
                            "fuelcell_patents",
                            "ice_patents",
                            "total_patents",
                            "citations_evpatents",
                            "num_trademarks"]]
df_new_patent = df_new_patent.copy()
df_new_patent["brand"] = df_new_patent["brand"].apply(clean)


merged = merged.merge(
    df_new_patent,
    on = ["brand", "year"],
    how = "left",
    suffixes=("", "_new")
)

# print(merged.columns.tolist())

keep_columns = [ 
    "ev_patents", "hybrid_patents", "both_patents",
    "fuelcell_patents", "ice_patents", "total_patents",
    "citations_evpatents", "num_trademarks"
]

for col in keep_columns:
    col_new = col + "_new"
    merged[col] = (merged[col].fillna(merged[col_new])
                   .infer_objects(copy=False))
    merged.drop(columns=[col_new], inplace=True)

print_matched_info(merged, "total_patents")

merged.drop_duplicates(subset=["brand", "model", "year", "powertrain", "quarter"], keep="first", inplace=True)

print_matched_info(merged, "edmunds_consumer_ratings")
print_matched_info(merged, "total_patents")

merged.to_excel("merged_with_all_ratings_and_patents_v8.xlsx", index=False)