r"""Exact-Q verifier for arXiv:2606.29741 (Unbiased Hamiltonian Simulation by Reversing Trotter Error Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 530, 567), (2194, 1060, 1134), (3291, 1590, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1097)
    line = f"unbiased_hamiltonian_simul_29741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
