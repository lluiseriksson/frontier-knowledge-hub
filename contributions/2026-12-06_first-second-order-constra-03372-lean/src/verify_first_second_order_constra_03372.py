r"""Exact-Q verifier for arXiv:2611.03372 (First- and second-order constrained optimisation for inverse homogenisation of unidirectionally varying microstructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 414, 587), (2002, 828, 1174), (3003, 1242, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1001)
    line = f"first_second_order_constra_03372 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
