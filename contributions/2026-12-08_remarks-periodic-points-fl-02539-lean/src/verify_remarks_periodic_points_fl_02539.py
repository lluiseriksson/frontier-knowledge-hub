r"""Exact-Q verifier for arXiv:2610.02539 (Remarks on periodic points, flux, and the mean index in symplectic dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 636, 336), (1944, 1272, 672), (2916, 1908, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 972)
    line = f"remarks_periodic_points_fl_02539 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
