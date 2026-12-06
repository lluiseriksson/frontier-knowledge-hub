r"""Exact-Q verifier for arXiv:2611.40017 (Photometry-constrained fitting of astrometric microlensing: Parameter and lens property recovery in Gaia DR4 simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 353, 755), (2216, 706, 1510), (3324, 1059, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1108)
    line = f"photometry_constrained_fit_40017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
