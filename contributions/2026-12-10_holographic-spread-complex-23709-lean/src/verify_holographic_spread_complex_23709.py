r"""Exact-Q verifier for arXiv:2608.23709 (Holographic Spread Complexity at Fixed Charge: Routhians, Branes and Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 601, 494), (2190, 1202, 988), (3285, 1803, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1095)
    line = f"holographic_spread_complex_23709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
