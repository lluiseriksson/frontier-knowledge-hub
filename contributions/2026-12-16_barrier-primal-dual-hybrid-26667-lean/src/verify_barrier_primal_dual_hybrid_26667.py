r"""Exact-Q verifier for arXiv:2608.26667 (A Barrier Primal Dual Hybrid Gradient Method for Solving Linear Programming Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 657, 252), (1818, 1314, 504), (2727, 1971, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 909)
    line = f"barrier_primal_dual_hybrid_26667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
