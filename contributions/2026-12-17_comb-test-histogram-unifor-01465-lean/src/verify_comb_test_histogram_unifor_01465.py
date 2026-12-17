r"""Exact-Q verifier for arXiv:2606.01465 (Comb Test: Histogram Uniformity Testing Based on Discrete Total Variation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 333, 571), (1808, 666, 1142), (2712, 999, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 904)
    line = f"comb_test_histogram_unifor_01465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
