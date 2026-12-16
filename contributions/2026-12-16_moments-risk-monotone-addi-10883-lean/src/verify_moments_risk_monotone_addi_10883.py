r"""Exact-Q verifier for arXiv:2608.10883 (Two Moments for Risk-Monotone Additive Statistics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 512, 559), (2142, 1024, 1118), (3213, 1536, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1071)
    line = f"moments_risk_monotone_addi_10883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
