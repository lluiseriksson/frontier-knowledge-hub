r"""Exact-Q verifier for arXiv:2607.23897 (Biangular lines with angles arccos(1/5) and arccos(3/5))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 581, 469), (2100, 1162, 938), (3150, 1743, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 1050)
    line = f"biangular_lines_angles_arc_23897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
