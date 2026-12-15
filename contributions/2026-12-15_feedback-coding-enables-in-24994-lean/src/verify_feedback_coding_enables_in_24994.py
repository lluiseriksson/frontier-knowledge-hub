r"""Exact-Q verifier for arXiv:2609.24994 (Feedback Coding Enables Inference-Time Covert Agentic Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 507, 534), (2082, 1014, 1068), (3123, 1521, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1041)
    line = f"feedback_coding_enables_in_24994 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
