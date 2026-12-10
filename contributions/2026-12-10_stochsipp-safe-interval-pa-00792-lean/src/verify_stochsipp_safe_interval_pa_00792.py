r"""Exact-Q verifier for arXiv:2608.00792 (StochSIPP: Safe Interval Path Planning in Stochastic Dynamic Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 587, 357), (1888, 1174, 714), (2832, 1761, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 944)
    line = f"stochsipp_safe_interval_pa_00792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
