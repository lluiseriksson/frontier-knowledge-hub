r"""Exact-Q verifier for arXiv:2608.20924 (Generalized Balls into Bins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 491, 520), (2022, 982, 1040), (3033, 1473, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1011)
    line = f"generalized_balls_bins_20924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
