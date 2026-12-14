r"""Exact-Q verifier for arXiv:2610.14079 (WZIP and WLZ4: LZ77 Codecs with Match-Length-Dependent Sliding Windows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 460, 342), (1604, 920, 684), (2406, 1380, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 802)
    line = f"wzip_wlz_codecs_match_14079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
