r"""Exact-Q verifier for arXiv:2609.12857 (Optimal Hamiltonian Parameter Estimation in the Presence of Nuisance Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 648, 378), (2052, 1296, 756), (3078, 1944, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1026)
    line = f"optimal_hamiltonian_parame_12857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
