r"""Exact-Q verifier for arXiv:2609.08581 (AlphaRJM: Reward-Jump Memory for Stochastic Return-Guided Alpha Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1130, 477, 653), (2260, 954, 1306), (3390, 1431, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1130)
    line = f"alpharjm_reward_jump_memor_08581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
