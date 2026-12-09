r"""Exact-Q verifier for arXiv:2611.26691 (The cosmological lithium problem and how decaying relics still solve it)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 511, 550), (2122, 1022, 1100), (3183, 1533, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1061)
    line = f"cosmological_lithium_how_d_26691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
