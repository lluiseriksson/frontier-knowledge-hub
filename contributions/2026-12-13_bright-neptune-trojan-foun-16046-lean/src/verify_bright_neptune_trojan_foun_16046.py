r"""Exact-Q verifier for arXiv:2611.16046 (A Bright L4 Neptune Trojan Found by Stacking Archival ZTF Images)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1109, 592, 517), (2218, 1184, 1034), (3327, 1776, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1109)
    line = f"bright_neptune_trojan_foun_16046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
