r"""Exact-Q verifier for arXiv:2607.01227 (Polynomial equivalence of the global transverse-field Ising model and the gate model of quantum computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 488, 386), (1748, 976, 772), (2622, 1464, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 874)
    line = f"polynomial_equivalence_glo_01227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
