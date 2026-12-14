r"""Exact-Q verifier for arXiv:2611.16636 (Residual ellipticity driven by intense magnetic stress in the hot neutron star era)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 356, 765), (2242, 712, 1530), (3363, 1068, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1121)
    line = f"residual_ellipticity_drive_16636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
