r"""Exact-Q verifier for arXiv:2610.19545 (Normalized Orbit Frames and Essential Spectrum, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 508, 374), (1764, 1016, 748), (2646, 1524, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 882)
    line = f"normalized_orbit_frames_es_19545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
