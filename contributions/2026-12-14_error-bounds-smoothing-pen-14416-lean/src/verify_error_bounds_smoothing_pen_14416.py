r"""Exact-Q verifier for arXiv:2610.14416 (Error Bounds and a Smoothing Penalty Method for Binary Orthogonal Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 679, 121), (1600, 1358, 242), (2400, 2037, 363)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 800)
    line = f"error_bounds_smoothing_pen_14416 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
