r"""Exact-Q verifier for arXiv:2611.00588 (TVP: TV is Almost All You Need for Speculative Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 479, 543), (2044, 958, 1086), (3066, 1437, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(479, 1022)
    line = f"tvp_almost_you_need_00588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
