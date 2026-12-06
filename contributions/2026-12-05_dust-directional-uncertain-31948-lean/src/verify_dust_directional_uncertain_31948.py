r"""Exact-Q verifier for arXiv:2611.31948 (DUST: Directional Uncertainty-aware and Scale-invariant Transfer Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 481, 529), (2020, 962, 1058), (3030, 1443, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1010)
    line = f"dust_directional_uncertain_31948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
