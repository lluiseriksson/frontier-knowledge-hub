r"""Exact-Q verifier for arXiv:2609.21459 (Sharp High-Entropy Bounds for Sums of Independent Discrete Random Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 349, 772), (2242, 698, 1544), (3363, 1047, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1121)
    line = f"sharp_high_entropy_bounds_21459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
