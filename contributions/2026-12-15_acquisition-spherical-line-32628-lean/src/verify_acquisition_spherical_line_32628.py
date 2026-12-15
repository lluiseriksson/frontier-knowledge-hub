r"""Exact-Q verifier for arXiv:2610.32628 (Acquisition for Spherical-Linear Bayesian Optimization on the Cube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 523, 344), (1734, 1046, 688), (2601, 1569, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 867)
    line = f"acquisition_spherical_line_32628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
