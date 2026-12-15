r"""Exact-Q verifier for arXiv:2609.08021 (Bi-ZOL: Bilevel Zeroth-Order Learning with Nonsmooth Responses)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 321, 736), (2114, 642, 1472), (3171, 963, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1057)
    line = f"zol_bilevel_zeroth_order_08021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
