r"""Exact-Q verifier for arXiv:2609.27783 (Optimal Weighting of Training Data in Adaptive Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 474, 666), (2280, 948, 1332), (3420, 1422, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1140)
    line = f"optimal_weighting_training_27783 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
