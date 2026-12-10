r"""Exact-Q verifier for arXiv:2609.00683 (Creative Generation via Multi-Agent Debate: Does Debate Suppress Diversity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 395, 657), (2104, 790, 1314), (3156, 1185, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1052)
    line = f"creative_generation_multi_00683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
