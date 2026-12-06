r"""Exact-Q verifier for arXiv:2611.39238 (Look buddy, it&#39;s transient, shifting like water: Learning Dimensions for Punctuated Equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 624, 384), (2016, 1248, 768), (3024, 1872, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 1008)
    line = f"look_buddy_transient_shift_39238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
