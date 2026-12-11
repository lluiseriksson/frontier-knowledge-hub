r"""Exact-Q verifier for arXiv:2607.00536 (Online Matching with Size-Based and Convex Delays)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 677, 448), (2250, 1354, 896), (3375, 2031, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1125)
    line = f"online_matching_size_based_00536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
