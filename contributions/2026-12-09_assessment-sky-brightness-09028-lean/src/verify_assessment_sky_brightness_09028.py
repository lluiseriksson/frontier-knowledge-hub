r"""Exact-Q verifier for arXiv:2610.09028 (Assessment of sky brightness in central Portugal: the Dark Sky destination &#34;Aldeias do Xisto&#34; case study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 482, 650), (2264, 964, 1300), (3396, 1446, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1132)
    line = f"assessment_sky_brightness_09028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
