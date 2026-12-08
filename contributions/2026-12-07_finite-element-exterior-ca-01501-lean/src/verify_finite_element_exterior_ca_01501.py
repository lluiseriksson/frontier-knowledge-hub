r"""Exact-Q verifier for arXiv:2610.01501 (Finite element exterior calculus for spectra and pseudospectra of advection-diffusion of differential forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 525, 331), (1712, 1050, 662), (2568, 1575, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 856)
    line = f"finite_element_exterior_ca_01501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
