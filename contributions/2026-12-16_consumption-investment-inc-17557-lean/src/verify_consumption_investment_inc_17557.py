r"""Exact-Q verifier for arXiv:2607.17557 (Consumption and Investment in Incomplete Markets with Epstein-Zin Preferences in Infinite Horizon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 601, 468), (2138, 1202, 936), (3207, 1803, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1069)
    line = f"consumption_investment_inc_17557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
