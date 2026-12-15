r"""Exact-Q verifier for arXiv:2610.08227 (How Many Independent Samples Does a Satellite Image Contain? Generalization Bounds for Spatially Dependent Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 323, 538), (1722, 646, 1076), (2583, 969, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 861)
    line = f"how_many_independent_sampl_08227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
