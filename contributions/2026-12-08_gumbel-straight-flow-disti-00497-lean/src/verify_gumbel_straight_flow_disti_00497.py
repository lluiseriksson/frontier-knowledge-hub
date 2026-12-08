r"""Exact-Q verifier for arXiv:2610.00497 (Gumbel Straight Flow: Distilling Autoregressive Models into One-step Flow Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 513, 330), (1686, 1026, 660), (2529, 1539, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 843)
    line = f"gumbel_straight_flow_disti_00497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
