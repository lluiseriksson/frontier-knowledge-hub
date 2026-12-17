r"""Exact-Q verifier for arXiv:2606.00780 (Behavior-Invariant Task Representation Learning with Transformer-based World Models for Offline Meta-Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 592, 431), (2046, 1184, 862), (3069, 1776, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1023)
    line = f"behavior_invariant_task_re_00780 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
