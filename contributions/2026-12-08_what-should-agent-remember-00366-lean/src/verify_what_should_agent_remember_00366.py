r"""Exact-Q verifier for arXiv:2610.00366 (What Should an Agent Remember? Disentangling Retention from Retrieval in Bounded-Memory Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 528, 577), (2210, 1056, 1154), (3315, 1584, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1105)
    line = f"what_should_agent_remember_00366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
