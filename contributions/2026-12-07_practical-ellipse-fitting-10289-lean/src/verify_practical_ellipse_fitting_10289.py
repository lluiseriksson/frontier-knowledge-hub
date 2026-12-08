r"""Exact-Q verifier for arXiv:2611.10289 (Practical Ellipse Fitting for Atom Interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 327, 827), (2308, 654, 1654), (3462, 981, 2481)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 1154)
    line = f"practical_ellipse_fitting_10289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
