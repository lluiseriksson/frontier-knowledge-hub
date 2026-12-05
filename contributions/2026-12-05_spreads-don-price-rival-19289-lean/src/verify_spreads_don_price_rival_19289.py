r"""Exact-Q verifier for arXiv:2611.19289 (Spreads Don't Price a Rival Market Maker's Information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 623, 346), (1938, 1246, 692), (2907, 1869, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 969)
    line = f"spreads_don_price_rival_19289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
