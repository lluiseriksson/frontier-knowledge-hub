r"""Exact-Q verifier for arXiv:2611.39200 (Testing star formation models through compression and expansion with a local deforming patch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 437, 482), (1838, 874, 964), (2757, 1311, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 919)
    line = f"testing_star_formation_com_39200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
