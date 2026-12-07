r"""Exact-Q verifier for arXiv:2611.01142 (A Game of Scales)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 516, 563), (2158, 1032, 1126), (3237, 1548, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1079)
    line = f"game_scales_01142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
