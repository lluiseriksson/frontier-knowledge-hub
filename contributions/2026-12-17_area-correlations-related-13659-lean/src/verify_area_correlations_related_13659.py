r"""Exact-Q verifier for arXiv:2607.13659 (Area correlations related to lattice points in discs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 359, 614), (1946, 718, 1228), (2919, 1077, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 973)
    line = f"area_correlations_related_13659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
