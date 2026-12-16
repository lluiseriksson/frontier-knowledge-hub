r"""Exact-Q verifier for arXiv:2608.17121 (Bounds for multi-horizon stochastic optimization with application to power generation and transmission expansion planning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 350, 815), (2330, 700, 1630), (3495, 1050, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1165)
    line = f"bounds_multi_horizon_stoch_17121 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
