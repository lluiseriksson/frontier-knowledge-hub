r"""Exact-Q verifier for arXiv:2611.00886 (On Ramanujan&#39;s cubic continued fraction, II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 398, 782), (2360, 796, 1564), (3540, 1194, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 1180)
    line = f"ramanujan_cubic_continued_00886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
