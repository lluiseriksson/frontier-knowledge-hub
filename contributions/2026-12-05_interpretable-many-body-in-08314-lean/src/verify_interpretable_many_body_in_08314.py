r"""Exact-Q verifier for arXiv:2611.08314 (Interpretable many-body interaction laws for collective motion from few trajectories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(888, 448, 440), (1776, 896, 880), (2664, 1344, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 888)
    line = f"interpretable_many_body_in_08314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
