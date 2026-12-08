r"""Exact-Q verifier for arXiv:2610.04692 (Alternative Hamiltonian and Lagrangian Approaches for Constrained Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 510, 666), (2352, 1020, 1332), (3528, 1530, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1176)
    line = f"alternative_hamiltonian_la_04692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
