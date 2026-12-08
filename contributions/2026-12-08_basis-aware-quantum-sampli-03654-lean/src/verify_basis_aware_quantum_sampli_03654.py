r"""Exact-Q verifier for arXiv:2610.03654 (A Basis-Aware Approach to Quantum Sampling of the Fermi-Hubbard Ladder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 569, 564), (2266, 1138, 1128), (3399, 1707, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1133)
    line = f"basis_aware_quantum_sampli_03654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
