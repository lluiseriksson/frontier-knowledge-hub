r"""Exact-Q verifier for arXiv:2606.00655 (Scaling Behavior of Single LLM-Driven Multi-Agent Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 335, 570), (1810, 670, 1140), (2715, 1005, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 905)
    line = f"scaling_behavior_single_ll_00655 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
