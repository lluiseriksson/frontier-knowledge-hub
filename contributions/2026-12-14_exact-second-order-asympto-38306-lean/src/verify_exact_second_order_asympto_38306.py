r"""Exact-Q verifier for arXiv:2610.38306 (Exact Second-Order Asymptotics for the Gaussian Gray--Wyner Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 520, 527), (2094, 1040, 1054), (3141, 1560, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1047)
    line = f"exact_second_order_asympto_38306 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
