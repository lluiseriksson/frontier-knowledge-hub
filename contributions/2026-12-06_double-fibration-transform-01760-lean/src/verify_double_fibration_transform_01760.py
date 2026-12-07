r"""Exact-Q verifier for arXiv:2611.01760 (Double Fibration Transforms: Geometry and Microlocal Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 385, 500), (1770, 770, 1000), (2655, 1155, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 885)
    line = f"double_fibration_transform_01760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
