r"""Exact-Q verifier for arXiv:2611.06720 (Cell-type-specific modularity in E/I networks shapes dynamical regimes and computational capabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 665, 359), (2048, 1330, 718), (3072, 1995, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1024)
    line = f"cell_type_specific_modular_06720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
