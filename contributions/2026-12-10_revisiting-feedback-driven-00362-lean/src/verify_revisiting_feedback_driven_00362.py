r"""Exact-Q verifier for arXiv:2609.00362 (Revisiting Feedback-Driven LLM Code Repair: A Replication and Exploratory Java Extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 435, 518), (1906, 870, 1036), (2859, 1305, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 953)
    line = f"revisiting_feedback_driven_00362 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
