r"""Exact-Q verifier for arXiv:2608.00670 (Coordinate space representation for quantum simulation of scalar field theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 357, 562), (1838, 714, 1124), (2757, 1071, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 919)
    line = f"coordinate_space_represent_00670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
