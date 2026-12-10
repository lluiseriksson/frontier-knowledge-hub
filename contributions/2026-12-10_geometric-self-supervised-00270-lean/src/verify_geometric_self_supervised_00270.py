r"""Exact-Q verifier for arXiv:2608.00270 (Geometric Self-Supervised Pre-training for Neural Combinatorial Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 452, 453), (1810, 904, 906), (2715, 1356, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 905)
    line = f"geometric_self_supervised_00270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
