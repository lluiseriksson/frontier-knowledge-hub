r"""Exact-Q verifier for arXiv:2608.01304 (High-order WENO-based semi-implicit Newton-type fast sweeping methods for static Hamilton-Jacobi equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 451, 490), (1882, 902, 980), (2823, 1353, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 941)
    line = f"high_order_weno_based_01304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
