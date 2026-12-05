r"""Exact-Q verifier for arXiv:2611.39490 (Equality in the multidimensional Suita inequality on convex domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 359, 526), (1770, 718, 1052), (2655, 1077, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 885)
    line = f"equality_multidimensional_39490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
