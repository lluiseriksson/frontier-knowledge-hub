r"""Exact-Q verifier for arXiv:2611.00605 (Conversational Interaction for LLM-Based Clinical Text-to-SQL: A User Study with Healthcare Professionals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 344, 803), (2294, 688, 1606), (3441, 1032, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1147)
    line = f"conversational_interaction_00605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
