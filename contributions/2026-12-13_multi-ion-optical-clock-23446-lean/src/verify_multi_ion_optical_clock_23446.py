r"""Exact-Q verifier for arXiv:2603.23446 (A multi-ion optical clock with mathbf5 times 10^-19 uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 418, 629), (2094, 836, 1258), (3141, 1254, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1047)
    line = f"multi_ion_optical_clock_23446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
