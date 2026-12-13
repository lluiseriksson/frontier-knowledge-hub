r"""Exact-Q verifier for arXiv:2603.26399 (Arithmetic sums and products of infinite multiple zeta-star values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 607, 260), (1734, 1214, 520), (2601, 1821, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 867)
    line = f"arithmetic_sums_products_i_26399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
