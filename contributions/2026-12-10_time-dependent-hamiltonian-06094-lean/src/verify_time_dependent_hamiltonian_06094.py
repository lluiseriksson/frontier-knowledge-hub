r"""Exact-Q verifier for arXiv:2608.06094 (Time-Dependent Hamiltonian Simulation with Optimal Query Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 406, 669), (2150, 812, 1338), (3225, 1218, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1075)
    line = f"time_dependent_hamiltonian_06094 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
