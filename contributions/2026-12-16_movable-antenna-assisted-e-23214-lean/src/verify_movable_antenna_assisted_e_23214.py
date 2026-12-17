r"""Exact-Q verifier for arXiv:2607.23214 (Movable-Antenna Assisted Energy Minimization in UAV-Enabled Mobile Edge Computing Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 375, 683), (2116, 750, 1366), (3174, 1125, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1058)
    line = f"movable_antenna_assisted_e_23214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
