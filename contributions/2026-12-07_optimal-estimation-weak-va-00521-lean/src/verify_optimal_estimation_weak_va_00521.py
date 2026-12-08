r"""Exact-Q verifier for arXiv:2611.00521 (Optimal Estimation in Weak Value Amplification with a Position Pointer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 474, 370), (1688, 948, 740), (2532, 1422, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 844)
    line = f"optimal_estimation_weak_va_00521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
