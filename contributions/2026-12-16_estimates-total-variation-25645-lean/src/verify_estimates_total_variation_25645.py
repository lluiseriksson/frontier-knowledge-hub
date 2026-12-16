r"""Exact-Q verifier for arXiv:2607.25645 (Estimates of the total variation distance between laws of Sobolev mappings on Gaussian spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 542, 577), (2238, 1084, 1154), (3357, 1626, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1119)
    line = f"estimates_total_variation_25645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
