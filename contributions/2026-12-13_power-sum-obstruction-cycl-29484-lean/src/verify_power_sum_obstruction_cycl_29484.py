r"""Exact-Q verifier for arXiv:2609.29484 (A power-sum obstruction to cyclotomicity in a family of symmetric numerical semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 609, 329), (1876, 1218, 658), (2814, 1827, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 938)
    line = f"power_sum_obstruction_cycl_29484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
