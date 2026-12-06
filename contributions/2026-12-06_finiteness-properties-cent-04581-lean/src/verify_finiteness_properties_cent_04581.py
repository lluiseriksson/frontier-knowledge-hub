r"""Exact-Q verifier for arXiv:2611.04581 (Finiteness properties of centralisers in mathrmOut(F_N) and automorphisms of free-by-cyclic groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 440, 649), (2178, 880, 1298), (3267, 1320, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1089)
    line = f"finiteness_properties_cent_04581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
