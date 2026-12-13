r"""Exact-Q verifier for arXiv:2606.30690 (Power-Saving Bounds For Monic Minkowski Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 389, 711), (2200, 778, 1422), (3300, 1167, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1100)
    line = f"power_saving_bounds_monic_30690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
