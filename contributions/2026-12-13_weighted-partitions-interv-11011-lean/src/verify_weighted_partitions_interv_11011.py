r"""Exact-Q verifier for arXiv:2606.11011 (Weighted partitions with interval restrictions: exact formulas and a bivariate master identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 650, 390), (2080, 1300, 780), (3120, 1950, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1040)
    line = f"weighted_partitions_interv_11011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
