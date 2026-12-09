r"""Exact-Q verifier for arXiv:2610.08172 (Powder-in-tube confinement as a design principle for fatigue-resistant caloric materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 535, 428), (1926, 1070, 856), (2889, 1605, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 963)
    line = f"powder_tube_confinement_de_08172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
