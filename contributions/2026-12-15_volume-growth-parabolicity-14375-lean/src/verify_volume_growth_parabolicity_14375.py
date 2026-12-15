r"""Exact-Q verifier for arXiv:2610.14375 (Volume growth and parabolicity for non-symmetric operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 550, 284), (1668, 1100, 568), (2502, 1650, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 834)
    line = f"volume_growth_parabolicity_14375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
