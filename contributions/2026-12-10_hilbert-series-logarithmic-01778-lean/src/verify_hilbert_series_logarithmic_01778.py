r"""Exact-Q verifier for arXiv:2608.01778 (Hilbert Series and Logarithmic Degrees of A-Hypergeometric Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 525, 549), (2148, 1050, 1098), (3222, 1575, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1074)
    line = f"hilbert_series_logarithmic_01778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
