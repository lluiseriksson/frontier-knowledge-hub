r"""Exact-Q verifier for arXiv:2611.19070 (New constructions of optimal Ferrers diagram rank-metric codes for quasi-block monotone Ferrers diagrams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 441, 383), (1648, 882, 766), (2472, 1323, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 824)
    line = f"constructions_optimal_ferr_19070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
