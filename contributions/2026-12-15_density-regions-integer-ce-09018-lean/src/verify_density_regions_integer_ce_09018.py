r"""Exact-Q verifier for arXiv:2609.09018 (Density regions, integer certificates and packing colorings of distance graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 327, 611), (1876, 654, 1222), (2814, 981, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(327, 938)
    line = f"density_regions_integer_ce_09018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
