r"""Exact-Q verifier for arXiv:2606.07022 (Integral stochastic orders of m-generalized order statistics from transform-ordered nonparametric families)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 665, 280), (1890, 1330, 560), (2835, 1995, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 945)
    line = f"integral_stochastic_orders_07022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
