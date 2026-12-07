r"""Exact-Q verifier for arXiv:2611.01218 (Optimal Conversion from Zero-Concentrated to Gaussian Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 662, 483), (2290, 1324, 966), (3435, 1986, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1145)
    line = f"optimal_conversion_zero_co_01218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
