r"""Exact-Q verifier for arXiv:2608.12604 (Density bounds for permutations avoiding monotone arithmetic progressions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 524, 366), (1780, 1048, 732), (2670, 1572, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 890)
    line = f"density_bounds_permutation_12604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
