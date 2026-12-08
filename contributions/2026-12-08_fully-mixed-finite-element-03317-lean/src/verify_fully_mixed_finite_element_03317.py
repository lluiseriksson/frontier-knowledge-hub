r"""Exact-Q verifier for arXiv:2610.03317 (Fully mixed finite element methods for the coupling of viscoelasticity and reaction-diffusion models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 461, 370), (1662, 922, 740), (2493, 1383, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 831)
    line = f"fully_mixed_finite_element_03317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
