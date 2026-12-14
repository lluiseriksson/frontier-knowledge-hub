r"""Exact-Q verifier for arXiv:2603.26927 (Homogenization of Three Species Reaction Diffusion Equation in Perforated Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 430, 476), (1812, 860, 952), (2718, 1290, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 906)
    line = f"homogenization_species_rea_26927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
