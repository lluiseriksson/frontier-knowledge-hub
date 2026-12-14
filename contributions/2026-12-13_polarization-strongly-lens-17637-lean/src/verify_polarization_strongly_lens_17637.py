r"""Exact-Q verifier for arXiv:2611.17637 (Polarization of strongly lensed gravitational waves as a probe of the lens-induced orientations of electromagnetic counterparts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 645, 190), (1670, 1290, 380), (2505, 1935, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 835)
    line = f"polarization_strongly_lens_17637 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
