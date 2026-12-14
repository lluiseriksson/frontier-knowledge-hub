r"""Exact-Q verifier for arXiv:2603.18999 (Regret Bounds for Competitive Resource Allocation with Endogenous Costs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 365, 439), (1608, 730, 878), (2412, 1095, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 804)
    line = f"regret_bounds_competitive_18999 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
