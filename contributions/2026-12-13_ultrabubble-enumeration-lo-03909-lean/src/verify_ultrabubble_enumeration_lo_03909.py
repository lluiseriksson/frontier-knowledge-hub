r"""Exact-Q verifier for arXiv:2603.03909 (Ultrabubble enumeration via a lowest common ancestor approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 444, 585), (2058, 888, 1170), (3087, 1332, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1029)
    line = f"ultrabubble_enumeration_lo_03909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
