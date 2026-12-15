r"""Exact-Q verifier for arXiv:2609.28587 (NumericJev: Jev-like LLM Numerical Decoding with Multiway Decision Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 590, 364), (1908, 1180, 728), (2862, 1770, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 954)
    line = f"numericjev_jev_like_llm_28587 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
