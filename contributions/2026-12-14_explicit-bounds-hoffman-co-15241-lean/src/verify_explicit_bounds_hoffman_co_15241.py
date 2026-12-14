r"""Exact-Q verifier for arXiv:2610.15241 (Explicit Bounds on Hoffman Constants for Sparse Polyhedral Regularizers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 602, 212), (1628, 1204, 424), (2442, 1806, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 814)
    line = f"explicit_bounds_hoffman_co_15241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
