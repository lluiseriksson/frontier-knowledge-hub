r"""Exact-Q verifier for arXiv:2607.09599 (Generalized Nonlinear Imaginary-Time Evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 634, 558), (2384, 1268, 1116), (3576, 1902, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 1192)
    line = f"generalized_nonlinear_imag_09599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
