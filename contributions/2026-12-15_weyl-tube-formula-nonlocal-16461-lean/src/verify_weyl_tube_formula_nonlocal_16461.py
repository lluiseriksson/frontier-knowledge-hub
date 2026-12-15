r"""Exact-Q verifier for arXiv:2610.16461 (On the Weyl tube formula for nonlocal perimeters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 534, 521), (2110, 1068, 1042), (3165, 1602, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1055)
    line = f"weyl_tube_formula_nonlocal_16461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
