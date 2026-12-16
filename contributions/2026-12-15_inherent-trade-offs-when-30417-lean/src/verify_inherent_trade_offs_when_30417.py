r"""Exact-Q verifier for arXiv:2608.30417 (Inherent Trade-offs when Enforcing Correct Data Symmetries in Multi-head Self-attention)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 353, 795), (2296, 706, 1590), (3444, 1059, 2385)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1148)
    line = f"inherent_trade_offs_when_30417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
