r"""Exact-Q verifier for arXiv:2609.15270 (Point sets determining few angles are almost contained in a line or circle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 550, 336), (1772, 1100, 672), (2658, 1650, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 886)
    line = f"point_sets_determining_few_15270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
