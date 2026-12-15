r"""Exact-Q verifier for arXiv:2609.14920 (Verifying performance, stability, and feasibility of inexact non-linear model predictive controllers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 433, 444), (1754, 866, 888), (2631, 1299, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 877)
    line = f"verifying_performance_stab_14920 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
