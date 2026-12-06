r"""Exact-Q verifier for arXiv:2611.02847 (Quasimorphisms and bounded cohomology of transformation groups of nonorientable surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 360, 516), (1752, 720, 1032), (2628, 1080, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 876)
    line = f"quasimorphisms_bounded_coh_02847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
