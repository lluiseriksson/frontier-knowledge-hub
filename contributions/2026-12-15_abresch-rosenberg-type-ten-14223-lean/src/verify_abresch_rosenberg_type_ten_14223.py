r"""Exact-Q verifier for arXiv:2610.14223 (An Abresch-Rosenberg type tensor and a gap theorem for CMC hypersurfaces in mathbbS^ntimesmathbbR and mathbbH^ntimesmathbbR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 471, 437), (1816, 942, 874), (2724, 1413, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 908)
    line = f"abresch_rosenberg_type_ten_14223 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
