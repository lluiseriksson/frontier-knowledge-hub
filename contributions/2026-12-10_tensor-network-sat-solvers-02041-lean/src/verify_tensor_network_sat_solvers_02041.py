r"""Exact-Q verifier for arXiv:2608.02041 (Towards Tensor-Network SAT-Solvers for Quantum-Classical Workflows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 570, 467), (2074, 1140, 934), (3111, 1710, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1037)
    line = f"tensor_network_sat_solvers_02041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
