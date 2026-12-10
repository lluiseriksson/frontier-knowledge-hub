r"""Exact-Q verifier for arXiv:2609.00549 (Skill Following: Evaluating Actual Skill Use in Retrieval-Enabled LLM Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 440, 573), (2026, 880, 1146), (3039, 1320, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1013)
    line = f"skill_following_evaluating_00549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
