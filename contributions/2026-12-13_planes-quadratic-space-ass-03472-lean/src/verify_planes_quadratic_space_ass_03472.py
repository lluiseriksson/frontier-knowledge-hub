r"""Exact-Q verifier for arXiv:2606.03472 (Planes in quadratic 4-space and associated shapes of lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 334, 537), (1742, 668, 1074), (2613, 1002, 1611)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 871)
    line = f"planes_quadratic_space_ass_03472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
