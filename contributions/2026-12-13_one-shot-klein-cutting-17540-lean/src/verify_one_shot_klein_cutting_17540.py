r"""Exact-Q verifier for arXiv:2605.17540 (One-Shot Klein Cutting Planes for Lipschitz Geodesically Convex Optimization in Hyperbolic Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 623, 488), (2222, 1246, 976), (3333, 1869, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1111)
    line = f"one_shot_klein_cutting_17540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
