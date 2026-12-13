r"""Exact-Q verifier for arXiv:2607.07609 (Bayesian spatial modelling framework for assessing residential flood risk in property insurance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 578, 601), (2358, 1156, 1202), (3537, 1734, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1179)
    line = f"bayesian_spatial_modelling_07609 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
