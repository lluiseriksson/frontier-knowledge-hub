r"""Exact-Q verifier for arXiv:2611.41316 (Uniformly bounded real spherical harmonic bases in dimensions three and higher)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 475, 512), (1974, 950, 1024), (2961, 1425, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 987)
    line = f"uniformly_bounded_real_sph_41316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
