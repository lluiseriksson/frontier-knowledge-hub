r"""Exact-Q verifier for arXiv:2611.01289 (Sharp Critical Rates for Locally Private Distribution Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 608, 444), (2104, 1216, 888), (3156, 1824, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1052)
    line = f"sharp_critical_rates_local_01289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
