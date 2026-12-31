from Bio.SeqUtils.ProtParam import ProteinAnalysis

AGGREGATION_MOTIFS = ["VVV", "III", "LLL", "FFF", "WWW"]

def analyze_protein_sequence(seq_id: str, raw_seq: str) -> dict:
    """Calculate biophysical and developability metrics for a protein sequence."""
    seq = raw_seq.strip().upper()
    analyzer = ProteinAnalysis(seq)

    mw_kda = round(analyzer.molecular_weight() / 1000, 2)
    pi = round(analyzer.isoelectric_point(), 2)
    instability = round(analyzer.instability_index(), 2)
    gravy = round(analyzer.gravy(), 2)
    cys_count = seq.count("C")
    deamidation = seq.count("NG") + seq.count("NS")
    agg_patches = sum(seq.count(motif) for motif in AGGREGATION_MOTIFS)

    passed = (instability < 40.0) and (deamidation <= 2) and (agg_patches == 0)

    return {
        "Sequence_ID": seq_id,
        "Length_aa": len(seq),
        "MW_kDa": mw_kda,
        "pI": pi,
        "Instability_Index": instability,
        "GRAVY": gravy,
        "Cysteines": cys_count,
        "Deamidation_Sites": deamidation,
        "Aggregation_Patches": agg_patches,
        "QC_Status": "PASS" if passed else "REVIEW"
    }
