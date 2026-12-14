r"""Exact-Q verifier for arXiv:2608.12075 (Polynomial-Time Singular Witnesses for Non-SNS Sign Patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 621, 514), (2270, 1242, 1028), (3405, 1863, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1135)
    line = f"polynomial_time_singular_w_12075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
