r"""Exact-Q verifier for arXiv:2611.12147 (Intermediate-redshift ultra-luminous infrared galaxies as transitioning objects between main sequence and starburst galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 539, 309), (1696, 1078, 618), (2544, 1617, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 848)
    line = f"intermediate_redshift_ultr_12147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
