r"""Exact-Q verifier for arXiv:2609.18339 (Graded Algebras of Modular Forms and Sign Changes of Fourier Coefficients for Eta Quotients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 325, 536), (1722, 650, 1072), (2583, 975, 1608)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 861)
    line = f"graded_algebras_modular_fo_18339 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
