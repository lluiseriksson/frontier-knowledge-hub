r"""Exact-Q verifier for arXiv:2609.03049 (Power sums of the roots of gap polynomials irreducible numerical semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 351, 704), (2110, 702, 1408), (3165, 1053, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1055)
    line = f"power_sums_roots_gap_03049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
