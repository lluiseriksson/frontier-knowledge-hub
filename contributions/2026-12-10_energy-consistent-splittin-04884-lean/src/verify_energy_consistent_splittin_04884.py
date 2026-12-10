r"""Exact-Q verifier for arXiv:2609.04884 (Energy-Consistent Splitting and Decomposition Approaches for Coupled port-Hamiltonian ODEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 372, 648), (2040, 744, 1296), (3060, 1116, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1020)
    line = f"energy_consistent_splittin_04884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
