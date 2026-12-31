# Bioprocess Sequence QC CLI

A modular command-line Python tool for rapid biophysical and developability screening of therapeutic antibodies (mAbs) and industrial enzymes from FASTA files.

## Why This Tool Matters
In upstream and downstream biologics manufacturing, sequence liabilities such as extreme isoelectric points (pI), high GRAVY hydrophobicity, deamidation motifs (`NG`/`NS`), and hydrophobic aggregation patches (`VVV`, `III`, `LLL`, `FFF`, `WWW`) directly impact purification yield and formulation stability.

## Features
- **Biophysical Profiling:** Calculates sequence length, Molecular Weight (kDa), Isoelectric Point (pI), Instability Index, and GRAVY hydrophobicity via Biopython.
- **Developability Liability Screening:** Detects disulfide-forming Cysteines, Asn deamidation hotspots, and hydrophobic aggregation stretches.
- **CLI Filtering & Export:** Supports `--only-pass` filtering and clean CSV report export via Pandas.
- **Automated Testing:** Verified with `pytest` unit tests.

## Quickstart
