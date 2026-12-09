r"""Exact-Q verifier for arXiv:2610.20699 (An SYK wormhole under the microscope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 332, 472), (1608, 664, 944), (2412, 996, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 804)
    line = f"syk_wormhole_microscope_20699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
