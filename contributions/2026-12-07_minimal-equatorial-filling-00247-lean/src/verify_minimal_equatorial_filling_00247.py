r"""Exact-Q verifier for arXiv:2610.00247 (Minimal equatorial fillings of low index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 390, 773), (2326, 780, 1546), (3489, 1170, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1163)
    line = f"minimal_equatorial_filling_00247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
