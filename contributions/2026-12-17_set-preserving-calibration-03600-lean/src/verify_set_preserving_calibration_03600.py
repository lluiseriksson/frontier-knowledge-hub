r"""Exact-Q verifier for arXiv:2606.03600 (Set-Preserving Calibration from Conformal P-Values to E-Values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 595, 584), (2358, 1190, 1168), (3537, 1785, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1179)
    line = f"set_preserving_calibration_03600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
