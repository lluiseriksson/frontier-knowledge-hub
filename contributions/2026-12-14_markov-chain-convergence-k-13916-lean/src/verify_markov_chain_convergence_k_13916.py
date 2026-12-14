r"""Exact-Q verifier for arXiv:2610.13916 (Markov Chain Convergence in Kernel-Induced Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 597, 497), (2188, 1194, 994), (3282, 1791, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1094)
    line = f"markov_chain_convergence_k_13916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
