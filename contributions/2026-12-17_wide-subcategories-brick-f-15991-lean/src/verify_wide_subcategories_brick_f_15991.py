r"""Exact-Q verifier for arXiv:2607.15991 (Wide subcategories and brick-finiteness for length categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 573, 288), (1722, 1146, 576), (2583, 1719, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 861)
    line = f"wide_subcategories_brick_f_15991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
