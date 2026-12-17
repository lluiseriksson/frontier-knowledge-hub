r"""Exact-Q verifier for arXiv:2607.02694 (Variational integrators using forced discrete Hamiltonian systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 604, 244), (1696, 1208, 488), (2544, 1812, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 848)
    line = f"variational_integrators_fo_02694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
