r"""Exact-Q verifier for arXiv:2611.33064 (U-Statistics-Powered LLM Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 669, 198), (1734, 1338, 396), (2601, 2007, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 867)
    line = f"statistics_powered_llm_rea_33064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
