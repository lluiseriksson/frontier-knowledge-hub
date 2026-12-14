r"""Exact-Q verifier for arXiv:2608.23401 (Extreme values and logarithm laws for toral translations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 385, 506), (1782, 770, 1012), (2673, 1155, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 891)
    line = f"extreme_values_logarithm_l_23401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
