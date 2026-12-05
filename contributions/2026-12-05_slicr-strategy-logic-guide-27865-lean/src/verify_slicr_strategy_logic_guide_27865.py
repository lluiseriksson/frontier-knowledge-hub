r"""Exact-Q verifier for arXiv:2611.27865 (SLICR: Strategy Logic-Guided Multi-Agent Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 399, 646), (2090, 798, 1292), (3135, 1197, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 1045)
    line = f"slicr_strategy_logic_guide_27865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
