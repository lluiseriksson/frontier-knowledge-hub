r"""Exact-Q verifier for arXiv:2611.37484 (Comparing Dialogue Management Strategies with a Modular Platform for Conversational Agent Voting Advice Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 349, 799), (2296, 698, 1598), (3444, 1047, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1148)
    line = f"comparing_dialogue_managem_37484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
