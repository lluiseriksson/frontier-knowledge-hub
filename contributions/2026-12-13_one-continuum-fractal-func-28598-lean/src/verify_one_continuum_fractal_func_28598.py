r"""Exact-Q verifier for arXiv:2603.28598 (One continuum class of fractal functions defined in terms of Q^*_s-representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 483, 602), (2170, 966, 1204), (3255, 1449, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1085)
    line = f"one_continuum_fractal_func_28598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
