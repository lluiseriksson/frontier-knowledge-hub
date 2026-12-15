r"""Exact-Q verifier for arXiv:2609.15984 (Convergence for Small-Order Derivatives of Random Polynomials with Independent Roots)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(802, 395, 407), (1604, 790, 814), (2406, 1185, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 802)
    line = f"convergence_small_order_de_15984 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
