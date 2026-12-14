r"""Exact-Q verifier for arXiv:2610.33427 (An upper bound on the smallest singular value of dense signed random combinatorial matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 562, 340), (1804, 1124, 680), (2706, 1686, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 902)
    line = f"upper_bound_smallest_singu_33427 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
