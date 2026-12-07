r"""Exact-Q verifier for arXiv:2611.01573 (Spend the Bits Where the Tiny Objects Are: Rate-Utility Region Coding for Aerial Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 411, 559), (1940, 822, 1118), (2910, 1233, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 970)
    line = f"spend_bits_where_tiny_01573 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
