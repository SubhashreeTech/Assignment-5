# Assignment-5
# Bioinformatics Assignment 5 – Reproducible Version Control Pipeline

## Overview

This repository demonstrates a reproducible version control strategy for a bioinformatics pipeline. The project uses Git to track pipeline code, reference datasets, and documentation so that previous analyses can be reconstructed, audited, and reproduced.

---

## Repository Structure

```
Assignment-5/
│
├── Inputs/
│      Input datasets
│
├── Assignment-1/
│      Question 1 implementation
│
├── Assignment_2/
│      Question 2 implementation
│
├── docs/
│      CHANGELOG.md
│
└── README.md
```

---

## Version Control Strategy

### Pipeline Code

Pipeline scripts are version controlled using Git.

Each completed assignment is committed with a descriptive commit message.

Example

```
git commit -m "Add Assignment 2 genotype processing pipeline"
```

Stable versions are tagged.

Example

```
v1.0-assignment1
v2.0-assignment2
```

---

### Reference Datasets

Small datasets are stored directly inside Git.

Examples

- Allele definition tables
- BED files
- Manifest files
- Example VCF files

---

## Traceability

Each report should record

- Git tag
- Commit hash
- Dataset versions
- Date
- Software environment

Example

```
Pipeline Version : v2.0-assignment2

Git Commit : 2008a24

Allele Table : Assignment_2_data.xlsx

Manifest : Assignment_2_data.xlsx

BED File : MGI_Exome_Capture_V5.bed
```

---

## Reconstructing Historical Results

To reproduce an earlier analysis

```
git checkout v2.0-assignment2
```

or

```
git checkout 2008a24
```

This restores the exact pipeline version.

The corresponding input datasets are loaded from the Inputs directory.
---

## Rollback Procedure

If an error is discovered

```
git checkout v1.0-assignment1
```

or

```
git revert <commit_hash>
```

The previous validated version is restored while preserving the project history.

---

## Documentation

Information changes are documented in

```
docs/CHANGELOG.md
```

Each modification is reviewed before being merged into the main branch.

