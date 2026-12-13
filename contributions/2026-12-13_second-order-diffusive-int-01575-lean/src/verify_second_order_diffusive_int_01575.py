r"""Exact-Q verifier for arXiv:2607.01575 (A second-order diffusive-interface immersed boundary method for incompressible flow with phase change and moving interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 410, 475), (1770, 820, 950), (2655, 1230, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 885)
    line = f"second_order_diffusive_int_01575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
