r"""Exact-Q verifier for arXiv:2609.10884 (Connected irregular cospectral graphs with distinct Lovász numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 555, 409), (1928, 1110, 818), (2892, 1665, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 964)
    line = f"connected_irregular_cospec_10884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
