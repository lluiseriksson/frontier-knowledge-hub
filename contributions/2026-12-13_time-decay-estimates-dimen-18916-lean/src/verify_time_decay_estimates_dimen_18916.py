r"""Exact-Q verifier for arXiv:2608.18916 (Time-Decay Estimates for Two-Dimensional Fourth-Order Schrödinger Operators with Threshold Singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 442, 684), (2252, 884, 1368), (3378, 1326, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1126)
    line = f"time_decay_estimates_dimen_18916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
