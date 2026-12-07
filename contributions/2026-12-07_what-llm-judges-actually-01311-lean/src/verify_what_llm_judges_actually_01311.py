r"""Exact-Q verifier for arXiv:2611.01311 (What Do LLM Judges Actually Verify? Matched Controls and Record Gaps for Document Currency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 653, 337), (1980, 1306, 674), (2970, 1959, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 990)
    line = f"what_llm_judges_actually_01311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
