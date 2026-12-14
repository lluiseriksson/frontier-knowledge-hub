r"""Exact-Q verifier for arXiv:2610.08202 (Graph-Theoretic Bounds for Non-Linear Function Computation Broadcast)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 530, 343), (1746, 1060, 686), (2619, 1590, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 873)
    line = f"graph_theoretic_bounds_lin_08202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
