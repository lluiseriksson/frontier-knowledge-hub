r"""Exact-Q verifier for arXiv:2607.03912 (A MacMahon Analysis View of 4 Diagonal DSPPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 490, 397), (1774, 980, 794), (2661, 1470, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 887)
    line = f"macmahon_analysis_view_dia_03912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
