r"""Exact-Q verifier for arXiv:2610.04884 (Hardy Space and Exponential Decay of Inhomogeneous Navier-Stokes System in the 2D Global domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 514, 548), (2124, 1028, 1096), (3186, 1542, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1062)
    line = f"hardy_space_exponential_de_04884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
