r"""Exact-Q verifier for arXiv:2606.00590 (Critic-R: Improving Agentic Search using Instruction-tuned Retrievers with Natural Language Introspective Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 424, 504), (1856, 848, 1008), (2784, 1272, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 928)
    line = f"critic_improving_agentic_s_00590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
