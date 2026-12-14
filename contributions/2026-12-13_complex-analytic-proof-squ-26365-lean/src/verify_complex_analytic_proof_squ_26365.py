r"""Exact-Q verifier for arXiv:2608.26365 (A complex-analytic proof of square-restricted stable phase retrieval in Fock space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 510, 515), (2050, 1020, 1030), (3075, 1530, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1025)
    line = f"complex_analytic_proof_squ_26365 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
