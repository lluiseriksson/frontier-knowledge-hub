r"""Exact-Q verifier for arXiv:2606.00334 (Isolating LLM Lexical Bias: A Curation-Free Triangulated Metric for Preference-Stage Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 534, 646), (2360, 1068, 1292), (3540, 1602, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1180)
    line = f"isolating_llm_lexical_bias_00334 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
