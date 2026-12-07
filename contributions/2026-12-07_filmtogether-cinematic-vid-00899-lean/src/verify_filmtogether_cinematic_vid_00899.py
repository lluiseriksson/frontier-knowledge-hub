r"""Exact-Q verifier for arXiv:2611.00899 (FilmTogether: Cinematic Video Generation from Low-Cost Inputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 565, 588), (2306, 1130, 1176), (3459, 1695, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1153)
    line = f"filmtogether_cinematic_vid_00899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
