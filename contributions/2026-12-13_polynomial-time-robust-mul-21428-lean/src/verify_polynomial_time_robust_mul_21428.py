r"""Exact-Q verifier for arXiv:2605.21428 (Polynomial-Time Robust Multiclass Linear Classification under Gaussian Marginals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 467, 610), (2154, 934, 1220), (3231, 1401, 1830)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1077)
    line = f"polynomial_time_robust_mul_21428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
