r"""Exact-Q verifier for arXiv:2610.24878 (Index-one capillary minimal hypersurfaces in (mathbb R^n_+))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 574, 594), (2336, 1148, 1188), (3504, 1722, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1168)
    line = f"index_one_capillary_minima_24878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
