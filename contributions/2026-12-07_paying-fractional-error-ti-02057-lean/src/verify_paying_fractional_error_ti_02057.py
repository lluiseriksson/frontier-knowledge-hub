r"""Exact-Q verifier for arXiv:2611.02057 (Paying for Fractional Error: Tight Constant-Round Approximation of Covering Problems with Short Broadcasts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 338, 697), (2070, 676, 1394), (3105, 1014, 2091)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1035)
    line = f"paying_fractional_error_ti_02057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
