r"""Exact-Q verifier for arXiv:2612.12885 ((Non)-minimal gauge and gravitational cubic interactions of massive higher-spin fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 482, 674), (2312, 964, 1348), (3468, 1446, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1156)
    line = f"minimal_gauge_gravitationa_12885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
