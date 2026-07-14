

import pandas as pd

micro_gt = pd.read_excel("/home/subhashree/Documents/Bioinformatics_assignment_07-07-2026(1)/Bioinformatics_assignment_07-07-2026/Assignment_2_data.xlsx", sheet_name="Microarray_genotype")
micro_gt

micro_gt.to_csv("/home/subhashree/Documents/Bioinformatics_assignment_07-07-2026(1)/Bioinformatics_assignment_07-07-2026/Results/Assignment_2/Assignment_2_microarray_genotypes.csv", index=False)

gsa_manifest = pd.read_excel("/home/subhashree/Documents/Bioinformatics_assignment_07-07-2026(1)/Bioinformatics_assignment_07-07-2026/Assignment_2_data.xlsx", sheet_name="GSA_manifest")
gsa_manifest

gsa_manifest.to_csv("/home/subhashree/Documents/Bioinformatics_assignment_07-07-2026(1)/Bioinformatics_assignment_07-07-2026/Results/Assignment_2/Assignment_2_GSA_manifest.csv", index=False)

merged = pd.merge(
    micro_gt,
    gsa_manifest,
    on="Probe_ID",
    how="inner"
)

merged

merged = merged.dropna(subset=["rsID"])
merged

complement = {
    "A": "T",
    "T": "A",
    "C": "G",
    "G": "C"
}
def flip_genotype(gt):
    if pd.isna(gt):
        return gt
    return "".join(complement.get(base, base) for base in str(gt))

sample_cols = [c for c in merged.columns if c.startswith("Sample")]

negative = merged["Strand"] == "-"

for col in sample_cols:
    merged.loc[negative, col] = merged.loc[negative, col].apply(flip_genotype)

merged.loc[negative, "Ref"] = merged.loc[negative, "Ref"].map(complement)
merged.loc[negative, "Alt"] = merged.loc[negative, "Alt"].map(complement)

# Desired column order
column_order = [
    "rsID",
    "Chromosome",
    "Position",
    "Ref",
    "Alt",
    "Probe_ID",
    "Sample_1",
    "Sample_2",
    "Sample_3"
]

merged = merged[column_order]

merged.to_csv("/home/subhashree/Documents/Bioinformatics_assignment_07-07-2026(1)/Bioinformatics_assignment_07-07-2026/Results/Assignment_2/processed_microarray_data.tsv",sep="\t" , index=False)

print("Processed microarray data saved to 'processed_microarray_data.tsv'.")