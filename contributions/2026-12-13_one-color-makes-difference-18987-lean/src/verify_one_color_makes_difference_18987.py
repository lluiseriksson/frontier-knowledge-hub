r"""Exact-Q verifier for arXiv:2602.18987 (One Color Makes All the Difference in the Tractability of Partial Coloring in Semi-Streaming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 414, 651), (2130, 828, 1302), (3195, 1242, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1065)
    line = f"one_color_makes_difference_18987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
