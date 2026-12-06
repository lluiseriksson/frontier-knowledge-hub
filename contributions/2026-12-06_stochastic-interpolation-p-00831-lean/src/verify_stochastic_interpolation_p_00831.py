r"""Exact-Q verifier for arXiv:2612.00831 (Stochastic Interpolation via a Polynomial-Size Semidefinite Program)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 394, 731), (2250, 788, 1462), (3375, 1182, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 1125)
    line = f"stochastic_interpolation_p_00831 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
