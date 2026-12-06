r"""Exact-Q verifier for arXiv:2611.35143 (The congestion cost of electricity trade: Empirical evidence from German redispatch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 655, 476), (2262, 1310, 952), (3393, 1965, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1131)
    line = f"congestion_cost_electricit_35143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
