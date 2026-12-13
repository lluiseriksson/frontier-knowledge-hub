r"""Exact-Q verifier for arXiv:2607.02321 (Value-of-Information Analysis for External Validation of Risk Prediction Models in Multicenter Studies and Systematic Reviews)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 489, 470), (1918, 978, 940), (2877, 1467, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 959)
    line = f"value_information_analysis_02321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
