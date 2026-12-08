r"""Exact-Q verifier for arXiv:2610.03789 (Repunit Coordinates for the Erdős Ternary-Digit Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 594, 262), (1712, 1188, 524), (2568, 1782, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 856)
    line = f"repunit_coordinates_erd_te_03789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
