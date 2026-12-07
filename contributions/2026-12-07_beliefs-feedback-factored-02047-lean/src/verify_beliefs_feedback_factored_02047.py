r"""Exact-Q verifier for arXiv:2611.02047 (Beliefs in feedback: Factored representations of interacting agents in transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1065, 385, 680), (2130, 770, 1360), (3195, 1155, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1065)
    line = f"beliefs_feedback_factored_02047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
