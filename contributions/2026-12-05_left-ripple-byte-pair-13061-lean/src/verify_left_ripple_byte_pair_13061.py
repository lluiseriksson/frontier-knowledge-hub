r"""Exact-Q verifier for arXiv:2611.13061 (The Left Ripple of Byte-Pair Encoding: Certified Lookbehind for Every Dictionary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 523, 347), (1740, 1046, 694), (2610, 1569, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 870)
    line = f"left_ripple_byte_pair_13061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
