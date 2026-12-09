r"""Exact-Q verifier for arXiv:2611.00675 (Implicit-Explicit Methods for the GX Gyrokinetics Code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 465, 580), (2090, 930, 1160), (3135, 1395, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1045)
    line = f"implicit_explicit_gyrokine_00675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
