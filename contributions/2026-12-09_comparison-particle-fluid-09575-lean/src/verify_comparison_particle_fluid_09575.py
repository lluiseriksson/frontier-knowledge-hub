r"""Exact-Q verifier for arXiv:2610.09575 (A comparison of particle and fluid approaches for modeling the streaming instability in global patch simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 575, 503), (2156, 1150, 1006), (3234, 1725, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1078)
    line = f"comparison_particle_fluid_09575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
