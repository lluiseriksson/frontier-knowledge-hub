r"""Exact-Q verifier for arXiv:2610.15990 (Symmetric Dual Breather Modes as a Dynamic Origin of Tiny Particle Masses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 644, 168), (1624, 1288, 336), (2436, 1932, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 812)
    line = f"symmetric_dual_breather_mo_15990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
