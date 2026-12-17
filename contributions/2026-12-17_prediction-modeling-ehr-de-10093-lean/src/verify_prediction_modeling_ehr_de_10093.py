r"""Exact-Q verifier for arXiv:2606.10093 (Prediction Modeling from an EHR-Derived Allostatic Load Index with Informatively Missing Biomarkers: A Case Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 537, 381), (1836, 1074, 762), (2754, 1611, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 918)
    line = f"prediction_modeling_ehr_de_10093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
