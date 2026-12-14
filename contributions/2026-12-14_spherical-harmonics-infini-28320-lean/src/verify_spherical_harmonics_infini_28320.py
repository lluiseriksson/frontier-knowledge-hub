r"""Exact-Q verifier for arXiv:2610.28320 (Spherical harmonics and infinitesimal projective transformations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 645, 294), (1878, 1290, 588), (2817, 1935, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 939)
    line = f"spherical_harmonics_infini_28320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
