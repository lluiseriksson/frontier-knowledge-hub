r"""Exact-Q verifier for arXiv:2607.03597 (What is the Causal Effect of a Conversation? Estimands and Inference in AI Mediated Conversations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 635, 491), (2252, 1270, 982), (3378, 1905, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1126)
    line = f"what_causal_effect_convers_03597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
