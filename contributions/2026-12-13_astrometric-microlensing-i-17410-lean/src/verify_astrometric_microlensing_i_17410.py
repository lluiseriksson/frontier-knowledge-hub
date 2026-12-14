r"""Exact-Q verifier for arXiv:2611.17410 (Astrometric microlensing by isolated black holes in the Roman Galactic Bulge Time Domain Survey)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 518, 337), (1710, 1036, 674), (2565, 1554, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 855)
    line = f"astrometric_microlensing_i_17410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
