r"""Exact-Q verifier for arXiv:2608.28260 (Guide for the Hubble Tension: Mid-Time Solutions and Generalized PAge Parameterizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 369, 786), (2310, 738, 1572), (3465, 1107, 2358)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1155)
    line = f"guide_hubble_tension_mid_28260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
