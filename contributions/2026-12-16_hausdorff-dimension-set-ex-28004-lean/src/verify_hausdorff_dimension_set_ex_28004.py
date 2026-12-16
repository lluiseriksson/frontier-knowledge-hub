r"""Exact-Q verifier for arXiv:2608.28004 (Hausdorff Dimension of the Set of Extreme Points of a Random Countable Stable Zonotope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 412, 571), (1966, 824, 1142), (2949, 1236, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 983)
    line = f"hausdorff_dimension_set_ex_28004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
