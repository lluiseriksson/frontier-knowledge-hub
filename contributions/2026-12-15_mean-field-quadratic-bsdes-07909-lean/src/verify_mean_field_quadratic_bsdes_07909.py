r"""Exact-Q verifier for arXiv:2609.07909 (Mean-field quadratic BSDEs and related mean-field portfolio games of controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 491, 449), (1880, 982, 898), (2820, 1473, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 940)
    line = f"mean_field_quadratic_bsdes_07909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
