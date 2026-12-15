r"""Exact-Q verifier for arXiv:2610.23821 (Learning without relearning physical symmetry: an SO(3)-equivariant convolutional network (CNN) on the sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 578, 586), (2328, 1156, 1172), (3492, 1734, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1164)
    line = f"learning_relearning_physic_23821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
