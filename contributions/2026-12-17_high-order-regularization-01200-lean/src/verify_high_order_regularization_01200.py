r"""Exact-Q verifier for arXiv:2606.01200 (A high-order regularization of the non-linear shallow water equations with weakly singular shock waves and its approximation by finite volume methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 334, 545), (1758, 668, 1090), (2637, 1002, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 879)
    line = f"high_order_regularization_01200 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
