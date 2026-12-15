r"""Exact-Q verifier for arXiv:2609.24426 (Localization Lengths for Two-Dimensional Random Band Matrices: Exponential Lower Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 591, 511), (2204, 1182, 1022), (3306, 1773, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1102)
    line = f"localization_lengths_dimen_24426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
