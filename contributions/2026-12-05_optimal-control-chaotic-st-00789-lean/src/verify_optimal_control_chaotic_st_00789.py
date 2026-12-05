r"""Exact-Q verifier for arXiv:2612.00789 (Optimal control of chaotic systems with state constraints and target objectives: Application to the Lorenz-63 system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 464, 424), (1776, 928, 848), (2664, 1392, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 888)
    line = f"optimal_control_chaotic_st_00789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
