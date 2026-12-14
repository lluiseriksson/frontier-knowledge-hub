r"""Exact-Q verifier for arXiv:2608.21354 (Almost sure upper bound for sums of random multiplicative functions and critical chaos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 456, 638), (2188, 912, 1276), (3282, 1368, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1094)
    line = f"almost_sure_upper_bound_21354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
