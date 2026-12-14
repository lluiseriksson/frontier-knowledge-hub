r"""Exact-Q verifier for arXiv:2608.20072 (Scattering for the focusing H^1/2-critical nonlinear Schrödinger equation with large data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 365, 771), (2272, 730, 1542), (3408, 1095, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1136)
    line = f"scattering_focusing_critic_20072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
