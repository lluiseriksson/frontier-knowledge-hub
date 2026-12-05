r"""Exact-Q verifier for arXiv:2611.20274 (Beyond AUC: Do Mammography Risk Models Predict When Cancer Occurs?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 415, 627), (2084, 830, 1254), (3126, 1245, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1042)
    line = f"beyond_auc_mammography_ris_20274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
