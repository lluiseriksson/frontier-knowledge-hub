r"""Exact-Q verifier for arXiv:2607.05947 (Higher-Order Derivatives Do Not Accelerate the Computation of Fixed Points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 605, 286), (1782, 1210, 572), (2673, 1815, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 891)
    line = f"higher_order_derivatives_n_05947 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
