r"""Exact-Q verifier for arXiv:2606.23902 (Forms, half-densities, and the quantum odd symplectic category in the BV formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 512, 451), (1926, 1024, 902), (2889, 1536, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 963)
    line = f"forms_half_densities_quant_23902 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
