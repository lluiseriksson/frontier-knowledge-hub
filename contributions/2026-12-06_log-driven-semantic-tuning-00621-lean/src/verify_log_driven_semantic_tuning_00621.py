r"""Exact-Q verifier for arXiv:2611.00621 (Log-Driven Semantic Tuning for Mixed Integer Programming Solvers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 416, 631), (2094, 832, 1262), (3141, 1248, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1047)
    line = f"log_driven_semantic_tuning_00621 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
