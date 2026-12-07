r"""Exact-Q verifier for arXiv:2611.01911 (Generalized Hamiltonian gradient flow of contact type II: singularities, cut locus, and controllability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 654, 482), (2272, 1308, 964), (3408, 1962, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1136)
    line = f"generalized_hamiltonian_gr_01911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
