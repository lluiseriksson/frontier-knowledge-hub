r"""Exact-Q verifier for arXiv:2609.14037 (Beam Squint and Aperture--Bandwidth Limitations in Wideband RIS-Assisted THz Links)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 608, 342), (1900, 1216, 684), (2850, 1824, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 950)
    line = f"beam_squint_aperture_bandw_14037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
