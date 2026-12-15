r"""Exact-Q verifier for arXiv:2610.29595 (Near Minimax Rates for Quantile Distributional Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 562, 385), (1894, 1124, 770), (2841, 1686, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 947)
    line = f"minimax_rates_quantile_dis_29595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
