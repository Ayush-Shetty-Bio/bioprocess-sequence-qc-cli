import argparse
import pandas as pd
from Bio import SeqIO
from src.qc_engine import analyze_protein_sequence

def main():
    parser = argparse.ArgumentParser(
        description="Bioprocess Sequence QC CLI: Biophysical & Developability Screener"
    )
    parser.add_argument("-i", "--input", required=True, help="Input FASTA file path")
    parser.add_argument("-o", "--output", required=True, help="Output CSV report path")
    parser.add_argument("--only-pass", action="store_true", help="Export only PASS candidates")
    args = parser.parse_args()

    results = []
    for record in SeqIO.parse(args.input, "fasta"):
        try:
            metrics = analyze_protein_sequence(record.id, str(record.seq))
            results.append(metrics)
        except ValueError as err:
            print(f"[WARNING] Skipping {record.id}: {err}")

    df = pd.DataFrame(results)
    if args.only_pass and not df.empty:
        df = df[df["QC_Status"] == "PASS"]

    df.to_csv(args.output, index=False)
    print(f"Processed {len(results)} sequences -> saved {len(df)} rows to {args.output}")

if __name__ == "__main__":
    main()
