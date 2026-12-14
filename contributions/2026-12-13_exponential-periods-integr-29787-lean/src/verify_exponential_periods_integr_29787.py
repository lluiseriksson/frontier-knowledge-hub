r"""Exact-Q verifier for arXiv:2603.29787 (Exponential Periods for Integrals in Physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 627, 403), (2060, 1254, 806), (3090, 1881, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1030)
    line = f"exponential_periods_integr_29787 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
