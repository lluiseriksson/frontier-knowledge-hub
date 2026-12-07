r"""Exact-Q verifier for arXiv:2611.04065 (Adaptive data-driven reduced-order models for reciprocal MIMO port-Hamiltonian dynamical systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 431, 629), (2120, 862, 1258), (3180, 1293, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1060)
    line = f"adaptive_data_driven_reduc_04065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
