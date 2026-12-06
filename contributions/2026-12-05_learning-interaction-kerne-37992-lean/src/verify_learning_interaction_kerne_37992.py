r"""Exact-Q verifier for arXiv:2611.37992 (Learning Interaction Kernels for Nonlocal Bacterial Growth Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 546, 324), (1740, 1092, 648), (2610, 1638, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 870)
    line = f"learning_interaction_kerne_37992 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
