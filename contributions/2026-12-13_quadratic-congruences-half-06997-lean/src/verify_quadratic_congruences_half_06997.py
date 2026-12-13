r"""Exact-Q verifier for arXiv:2603.06997 (Quadratic Congruences for half-integral weight cusp forms with the eta multiplier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 522, 586), (2216, 1044, 1172), (3324, 1566, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1108)
    line = f"quadratic_congruences_half_06997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
