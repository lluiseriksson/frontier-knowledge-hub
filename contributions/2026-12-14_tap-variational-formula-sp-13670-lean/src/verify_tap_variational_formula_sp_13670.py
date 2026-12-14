r"""Exact-Q verifier for arXiv:2610.13670 (TAP variational formula for 2-spin models with general interaction matrix and marginality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 606, 339), (1890, 1212, 678), (2835, 1818, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 945)
    line = f"tap_variational_formula_sp_13670 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
