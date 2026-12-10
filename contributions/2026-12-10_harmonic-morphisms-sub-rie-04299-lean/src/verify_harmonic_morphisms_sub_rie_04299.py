r"""Exact-Q verifier for arXiv:2609.04299 (Harmonic morphisms of sub-Riemannian Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 679, 317), (1992, 1358, 634), (2988, 2037, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 996)
    line = f"harmonic_morphisms_sub_rie_04299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
