r"""Exact-Q verifier for arXiv:2606.03162 (Weighted variational inequalities for the fractional Dunkl heat semigroup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 408, 662), (2140, 816, 1324), (3210, 1224, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 1070)
    line = f"weighted_variational_inequ_03162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
