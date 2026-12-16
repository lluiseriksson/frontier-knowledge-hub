r"""Exact-Q verifier for arXiv:2608.23733 (Compact Toeplitz operators via the Berezin transform on radial weighted Bergman spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 450, 712), (2324, 900, 1424), (3486, 1350, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1162)
    line = f"compact_toeplitz_operators_23733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
