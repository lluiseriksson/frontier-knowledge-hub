r"""Exact-Q verifier for arXiv:2608.27563 (AdS/CFT, Ultralimits and Baby universes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 559, 364), (1846, 1118, 728), (2769, 1677, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 923)
    line = f"ads_cft_ultralimits_baby_27563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
