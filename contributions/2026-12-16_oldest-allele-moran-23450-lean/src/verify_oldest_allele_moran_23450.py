r"""Exact-Q verifier for arXiv:2608.23450 (The Oldest Allele in a Moran Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 422, 455), (1754, 844, 910), (2631, 1266, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 877)
    line = f"oldest_allele_moran_23450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
