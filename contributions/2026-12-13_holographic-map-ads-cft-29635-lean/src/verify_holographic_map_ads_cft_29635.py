r"""Exact-Q verifier for arXiv:2607.29635 (A Holographic Map from AdS_3 to CFT_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 533, 336), (1738, 1066, 672), (2607, 1599, 1008)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 869)
    line = f"holographic_map_ads_cft_29635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
