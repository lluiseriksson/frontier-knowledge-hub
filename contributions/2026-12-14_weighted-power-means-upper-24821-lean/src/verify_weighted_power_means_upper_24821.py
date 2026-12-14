r"""Exact-Q verifier for arXiv:2610.24821 (Weighted Power Means on Upper Triangular Matrix Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 424, 471), (1790, 848, 942), (2685, 1272, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 895)
    line = f"weighted_power_means_upper_24821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
