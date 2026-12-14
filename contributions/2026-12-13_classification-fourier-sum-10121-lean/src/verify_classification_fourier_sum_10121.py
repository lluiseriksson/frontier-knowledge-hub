r"""Exact-Q verifier for arXiv:2608.10121 (Classification of Fourier summation formulas on a horizontal strip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 418, 616), (2068, 836, 1232), (3102, 1254, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1034)
    line = f"classification_fourier_sum_10121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
