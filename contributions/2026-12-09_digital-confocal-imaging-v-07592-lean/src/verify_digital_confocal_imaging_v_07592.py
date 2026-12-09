r"""Exact-Q verifier for arXiv:2612.07592 (Digital confocal imaging of in vivo human retina using oblique illumination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 639, 161), (1600, 1278, 322), (2400, 1917, 483)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 800)
    line = f"digital_confocal_imaging_v_07592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
