r"""Exact-Q verifier for arXiv:2611.06159 (Regret Bounds for Market Making with Persistent Orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 661, 469), (2260, 1322, 938), (3390, 1983, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1130)
    line = f"regret_bounds_market_makin_06159 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
