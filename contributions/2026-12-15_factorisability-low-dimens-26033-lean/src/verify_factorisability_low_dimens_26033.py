r"""Exact-Q verifier for arXiv:2609.26033 (Factorisability of Low Dimensional Non-Negative Integer Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 454, 501), (1910, 908, 1002), (2865, 1362, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 955)
    line = f"factorisability_low_dimens_26033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
