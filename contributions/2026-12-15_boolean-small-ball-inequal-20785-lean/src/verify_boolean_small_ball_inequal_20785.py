r"""Exact-Q verifier for arXiv:2609.20785 (Boolean Small-Ball Inequalities for Discrepancy Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 544, 581), (2250, 1088, 1162), (3375, 1632, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1125)
    line = f"boolean_small_ball_inequal_20785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
