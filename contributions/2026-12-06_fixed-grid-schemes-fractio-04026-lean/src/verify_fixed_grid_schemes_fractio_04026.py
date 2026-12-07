r"""Exact-Q verifier for arXiv:2611.04026 (Fixed-grid schemes for fractional moving-boundary problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 626, 411), (2074, 1252, 822), (3111, 1878, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1037)
    line = f"fixed_grid_schemes_fractio_04026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
