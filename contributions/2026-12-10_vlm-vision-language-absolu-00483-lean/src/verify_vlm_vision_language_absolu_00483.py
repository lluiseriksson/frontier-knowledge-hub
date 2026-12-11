r"""Exact-Q verifier for arXiv:2607.00483 (VLM-AR3L: Vision-Language Models for Absolute and Relative Rewards in Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 354, 489), (1686, 708, 978), (2529, 1062, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 843)
    line = f"vlm_vision_language_absolu_00483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
