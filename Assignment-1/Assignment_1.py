#Assignment 1

import pandas as pd 

df = pd.read_excel("/home/subhashree/Documents/Bioinformatics_assignment_07-07-2026(1)/Bioinformatics_assignment_07-07-2026/Assignment_1_data.xlsx", sheet_name="INPUT", header=None)

df

# Row containing rsIDs
rsids = df.iloc[5]
rsids

output = []


for i in range(7, len(df)):
    allele = str(df.iloc[i, 0]).strip()

    # Skip empty rows
    if allele == "nan":
        continue

    variants = []

    # Check every variant column
    for j in range(1, len(df.columns)):
        if pd.notna(df.iloc[i, j]):          # allele has this variant
            rsid = rsids.iloc[j]

            # Keep only valid rsIDs
            if pd.notna(rsid) and str(rsid).startswith("rs"):
                variants.append(str(rsid))

    output.append({
        "Alleles": allele,
        "Variants": ", ".join(variants)
    })

result = pd.DataFrame(output)
result

# TSV
result.to_csv(
    "Assignment_1_alleles_variants.tsv",
    sep="\t",
    index=False
)
