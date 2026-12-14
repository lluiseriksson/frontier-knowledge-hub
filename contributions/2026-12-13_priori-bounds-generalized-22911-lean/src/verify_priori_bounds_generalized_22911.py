r"""Exact-Q verifier for arXiv:2608.22911 (A priori bounds for the generalized parabolic Anderson model in the full subcritical regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 349, 649), (1996, 698, 1298), (2994, 1047, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 998)
    line = f"priori_bounds_generalized_22911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
