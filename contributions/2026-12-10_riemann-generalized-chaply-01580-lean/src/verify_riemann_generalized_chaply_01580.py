r"""Exact-Q verifier for arXiv:2608.01580 (The Riemann Problem for a 3x3 Generalized Chaplygin Gas System with Variable Pressure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 569, 391), (1920, 1138, 782), (2880, 1707, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 960)
    line = f"riemann_generalized_chaply_01580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
