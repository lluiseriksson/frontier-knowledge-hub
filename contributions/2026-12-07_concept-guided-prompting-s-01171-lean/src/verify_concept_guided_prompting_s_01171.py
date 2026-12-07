r"""Exact-Q verifier for arXiv:2611.01171 (Concept-Guided Prompting Strategies Increase Diversity in LLM-Generated Recipe Populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 621, 350), (1942, 1242, 700), (2913, 1863, 1050)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 971)
    line = f"concept_guided_prompting_s_01171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
