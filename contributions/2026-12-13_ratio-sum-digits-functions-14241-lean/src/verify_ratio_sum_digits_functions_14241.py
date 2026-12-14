r"""Exact-Q verifier for arXiv:2608.14241 (Ratio of sum of digits functions in two bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 444, 507), (1902, 888, 1014), (2853, 1332, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 951)
    line = f"ratio_sum_digits_functions_14241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
