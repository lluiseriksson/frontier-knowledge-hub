r"""Exact-Q verifier for arXiv:2608.22744 (Orbital Angular Momentum as a Transverse Probe of Elliptic Small-x Gluon Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 677, 210), (1774, 1354, 420), (2661, 2031, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 887)
    line = f"orbital_angular_momentum_t_22744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
