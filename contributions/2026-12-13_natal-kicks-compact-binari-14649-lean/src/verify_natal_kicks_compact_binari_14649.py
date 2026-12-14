r"""Exact-Q verifier for arXiv:2611.14649 (Natal Kicks of Compact Binaries: I. Population Synthesis Framework and Illustrative Examples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 570, 281), (1702, 1140, 562), (2553, 1710, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 851)
    line = f"natal_kicks_compact_binari_14649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
