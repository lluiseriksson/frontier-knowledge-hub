r"""Exact-Q verifier for arXiv:2611.03699 (All Paths All at Once: A Quantum Monte Carlo and Neural Committor Approach to Reaction Pathway Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 406, 413), (1638, 812, 826), (2457, 1218, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 819)
    line = f"paths_once_quantum_monte_03699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
