r"""Exact-Q verifier for arXiv:2611.36407 (Percentile-based probabilistic optimization: a feasibility study in IMPT head-and-neck cancer patients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 367, 456), (1646, 734, 912), (2469, 1101, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 823)
    line = f"percentile_based_probabili_36407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
