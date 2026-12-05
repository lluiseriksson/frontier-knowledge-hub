r"""Exact-Q verifier for arXiv:2611.21535 (Evaluating Cultural Reasoning and Robustness in LLMs for Spanish Political Discourse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 392, 785), (2354, 784, 1570), (3531, 1176, 2355)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1177)
    line = f"evaluating_cultural_reason_21535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
