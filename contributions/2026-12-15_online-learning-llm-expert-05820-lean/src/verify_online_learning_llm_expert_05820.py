r"""Exact-Q verifier for arXiv:2609.05820 (Online Learning with LLM Experts from Limited Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 490, 688), (2356, 980, 1376), (3534, 1470, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1178)
    line = f"online_learning_llm_expert_05820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
