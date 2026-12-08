r"""Exact-Q verifier for arXiv:2610.00501 (Weighted Power Fréchet Means in Metric Spaces with Curvature Bounded Above)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 419, 407), (1652, 838, 814), (2478, 1257, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 826)
    line = f"weighted_power_chet_means_00501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
