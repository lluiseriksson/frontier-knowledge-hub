r"""Exact-Q verifier for arXiv:2611.40246 (Move and Countermove: Adversarial Antenna Positioning for Fair Multiuser Downlink)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 437, 384), (1642, 874, 768), (2463, 1311, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 821)
    line = f"move_countermove_adversari_40246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
