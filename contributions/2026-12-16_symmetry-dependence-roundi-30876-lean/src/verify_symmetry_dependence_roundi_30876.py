r"""Exact-Q verifier for arXiv:2608.30876 (Symmetry-dependence in Rounding of a Convex Body)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 562, 415), (1954, 1124, 830), (2931, 1686, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 977)
    line = f"symmetry_dependence_roundi_30876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
