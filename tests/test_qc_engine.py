from src.qc_engine import analyze_protein_sequence

def test_stable_clean_peptide():
    # Short stable peptide with zero NG/NS deamidation or hydrophobic patches
    res = analyze_protein_sequence("TEST_PASS", "ACDEFGHIKLMNPQRSTVWY")
    assert res["Sequence_ID"] == "TEST_PASS"
    assert res["Length_aa"] == 20
    assert res["Cysteines"] == 1
    assert res["Deamidation_Sites"] == 0
    assert res["Aggregation_Patches"] == 0

def test_hotspot_detection():
    # Sequence containing NG, NS deamidation sites and VVV/III aggregation patches
    res = analyze_protein_sequence("TEST_FAIL", "MNGNSVVVIIIAAA")
    assert res["Deamidation_Sites"] == 2
    assert res["Aggregation_Patches"] == 2
    assert res["QC_Status"] == "REVIEW"
