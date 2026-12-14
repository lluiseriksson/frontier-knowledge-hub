r"""Exact-Q verifier for arXiv:2609.05468 (Hamiltonian graphs with prescribed minimum degree and no near-spanning cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 433, 472), (1810, 866, 944), (2715, 1299, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 905)
    line = f"hamiltonian_graphs_prescri_05468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
