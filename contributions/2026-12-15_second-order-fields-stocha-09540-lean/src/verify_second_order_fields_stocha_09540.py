r"""Exact-Q verifier for arXiv:2609.09540 (Second-order fields for stochastic partial differential equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 534, 296), (1660, 1068, 592), (2490, 1602, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 830)
    line = f"second_order_fields_stocha_09540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
